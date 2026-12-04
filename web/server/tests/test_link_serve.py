"""What this server sends a linked server (requirements S11.3, S11.5): the items shared with
that link's live people, each named and owned as its screens show it."""

import datetime as dt

from conftest import make_user
from sqlalchemy import select

from moolakata import ids
from moolakata.store.entities.users import User
from moolakata.store.tables.shares import CLASSES

READ = CLASSES["read"]


def _link(s, name: str) -> str:
    from moolakata.store.entities.links import Link

    row = Link(id=ids.new_id("Link"), state="active", role="inviter", peerName=name)
    s.add(row)
    s.flush()
    return row.id


def _directory(s, link_id: str, *names: str) -> dict[str, User]:
    """The peer's users as its directory names them, kept here as remote users by name."""
    from moolakata.links import manage
    from moolakata.store.entities.links import Link

    users = [{"id": n.lower(), "displayName": n} for n in names]
    manage.apply_directory(s, s.get(Link, link_id), {"users": users})
    return {u.displayName: u for u in s.scalars(select(User).where(User.linkId == link_id))}


def _share(s, kind: str, target: str, user: User, at: dt.datetime, **kw) -> None:
    from moolakata.store.entities.sharing import SHARE_ENTITIES
    from moolakata.store.tables.shares import SHARES

    s.add(
        SHARE_ENTITIES[kind](
            id=ids.new_id(SHARES[kind].info["prefix"]),
            targetId=target,
            accessClassId=kw.pop("access", READ),
            userId=user.id,
            createdAt=at,
            **kw,
        )
    )


def _at(hour: int) -> dt.datetime:
    return dt.datetime(2026, 11, 1, hour, 30, tzinfo=dt.UTC)


def _sent(srv, link_id: str) -> tuple[dict, set[str]]:
    from moolakata.links import serve

    items, people = serve.shared_items(srv, link_id)
    got = {
        i.id: (i.kind, i.name, i.ownerName, i.sharedAt, i.viewers, i.includeReceipts)
        for i in items.values()
    }
    return got, {u.remoteId for u in people.values()}


def test_a_link_is_sent_what_its_live_people_may_read_each_named_and_owned_as_shown(server):
    """S11.3, S11.5: an item crosses when it is shared at Read with a person of this link who is
    neither removed nor inactive, as one item naming each of them, shared since its share was
    made; a giving plan is named as the Share dialog names it, a gift plan by its person, and an
    item with no owner is owned by "?". A gift plan for one of that server's own people never
    crosses (S7.8.5)."""
    from moolakata import people
    from moolakata.store.entities.accounts import Account
    from moolakata.store.entities.education import GiftPlan, Person
    from moolakata.store.entities.giving import GivingPlan

    make_user(server, "jane")
    make_user(server, "bob")
    with server.db.tx(unscoped="test") as s:
        jane, bob = (
            s.scalars(select(User).where(User.username == n)).one() for n in ("jane", "bob")
        )
        ours, theirs = _link(s, "doe-parents"), _link(s, "doe-cousins")
        _directory(s, ours, "Bart", "Lisa", "Maggie", "Homer")
        remote = _directory(s, ours, "Bart", "Lisa", "Homer")  # Maggie removed there
        remote["Homer"].active = False
        patty = _directory(s, theirs, "Patty")["Patty"]
        bart, lisa = remote["Bart"], remote["Lisa"]

        def account(name: str) -> str:
            a = Account(id=ids.new_id("Acct"), ownerId=jane.id, name=name, type="checking")
            s.add(a)
            return a.id

        checking = account("Checking")
        _share(s, "account", checking, bart, _at(9))
        _share(s, "account", checking, lisa, _at(9), includeReceipts=True)
        _share(s, "account", checking, bob, _at(9))  # a local reader is no one's on the link
        _share(s, "account", account("Savings"), patty, _at(9))  # the other link's
        _share(s, "account", account("Maggie's"), remote["Maggie"], _at(9))
        _share(s, "account", account("Homer's"), remote["Homer"], _at(9))

        giving = GivingPlan(id=ids.new_id("GvPln"), ownerId=jane.id, year=2025)
        grandma = people.make(s, "Grandma", "female", jane.id)
        for_grandma = GiftPlan(id=ids.new_id("GfPln"), ownerId=jane.id, personId=grandma.id)
        for_bart = GiftPlan(id=ids.new_id("GfPln"), ownerId=jane.id, personId=bart.personId)
        # A person no user owns, as a user's own person is (S10.10.1).
        abe = Person(id=ids.new_id("Persn"), name="Abe", sex="male")
        s.add_all([giving, for_grandma, for_bart, abe])
        s.flush()
        _share(s, "giving-plan", giving.id, lisa, _at(10))
        _share(s, "gift-plan", for_grandma.id, bart, _at(11))
        _share(s, "gift-plan", for_bart.id, lisa, _at(11))
        _share(s, "person", abe.id, bart, _at(12))
        ids_ = (checking, giving.id, for_grandma.id, abe.id)

    got, names = _sent(server, ours)
    checking, giving, for_grandma, abe = ids_
    assert got == {
        checking: ("account", "Checking", "Jane", _at(9).isoformat(), {"bart", "lisa"}, True),
        giving: ("giving-plan", "Giving plan 2025", "Jane", _at(10).isoformat(), {"lisa"}, False),
        for_grandma: ("gift-plan", "Grandma", "Jane", _at(11).isoformat(), {"bart"}, False),
        abe: ("person", "Abe", "?", _at(12).isoformat(), {"bart"}, False),
    }
    assert names == {"bart", "lisa"}


def test_an_item_since_deleted_is_never_sent_even_if_handed_over(server, monkeypatch):
    """S11.3: a deleted item never crosses, though its share is still live. Kept as a second
    guard behind `sharing.item`'s own refusal: the stand-in hands the deleted row over."""
    from moolakata import sharing
    from moolakata.store.entities.accounts import Account

    make_user(server, "jane")
    with server.db.tx(unscoped="test") as s:
        jane = s.scalars(select(User).where(User.username == "jane")).one()
        ours = _link(s, "doe-parents")
        bart = _directory(s, ours, "Bart")["Bart"]
        kept = Account(id=ids.new_id("Acct"), ownerId=jane.id, name="Checking", type="checking")
        gone = Account(id=ids.new_id("Acct"), ownerId=jane.id, name="Savings", type="savings")
        gone.mark_deleted(None)
        s.add_all([kept, gone])
        _share(s, "account", kept.id, bart, _at(9))
        _share(s, "account", gone.id, bart, _at(9))
        kept_id = kept.id

    monkeypatch.setattr(sharing, "item", lambda s, kind, item_id: s.get(Account, item_id))
    got, _ = _sent(server, ours)
    assert list(got) == [kept_id]
