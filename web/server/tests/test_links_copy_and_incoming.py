"""Settings › Linked Servers as an admin sees each link (requirements S11.7, S11.9): its copy's
access key, size, items and whether it is unlocked, and the shares it brings in and sends,
oldest first."""

import datetime as dt
import json

import pytest
from conftest import make_user, sign_in
from sqlalchemy import event, select

from moolakata import clock, ids
from moolakata.links import copies
from moolakata.store.entities.links import Link, LinkedItem
from moolakata.store.entities.users import User

# A fixed moment, so the times a link shows are exactly the ones set.
T0 = dt.datetime(2026, 6, 15, 12, tzinfo=dt.UTC)


@pytest.fixture
def fixed(server):
    clock.fix(T0)
    yield
    clock.fix(None)


def _iso(at: dt.datetime) -> str:
    return at.isoformat().replace("+00:00", "Z")


def _id_of(c) -> str:
    return c.get("/ui/api/session").json()["user"]["id"]


def _link(server, items: list[tuple[dt.datetime, list[str]]], state: str = "active") -> str:
    """A link bringing in one account per entry of `items`: shared then, naming those users,
    made in the order given."""
    link_id = ids.new_id("Link")
    with server.db.tx(unscoped="test") as s:
        s.add(Link(id=link_id, state=state, role="joiner", peerName=f"peer-{link_id[-6:]}",
                   householdName="Jeremy & Candace", address="https://parents.test",
                   peerKey=link_id[-26:].ljust(43, "k")))  # fmt: skip
        s.flush()
        for k, (shared, viewers) in enumerate(items):
            s.add(LinkedItem(id=ids.new_id("LItem"), linkId=link_id, remoteId=f"Acct_{k}",
                             kind="account", ownerName=f"Owner {k}", sharedAt=shared,
                             viewers=json.dumps(viewers), includeReceipts=k == 0,
                             createdAt=clock.now()))  # fmt: skip
    return link_id


def _links(admin) -> dict[str, dict]:
    r = admin.get("/ui/api/settings/links")
    assert r.status_code == 200, r.text
    return {x["id"]: x for x in r.json()["links"]}


def test_a_links_copy_shows_its_key_its_items_and_who_unlocked_it_until_it_locks(
    server, admin_client, fixed
):
    """S11.7, S11.9.4: each link's copy as its admin sees it: when its access key was made and
    by whom, its size and receipts, the items it brought in (its own, not another link's),
    whether it is unlocked, by whom and when, and how long until it locks, unused. An admin
    looking is no use of the copy: it locks as it would have."""
    make_user(server, "jane")
    jane = sign_in(server, "jane")
    me = _id_of(jane)
    keyed = _link(server, [(T0, [me]), (T0, [me])])
    bare = _link(server, [(T0, [me])])
    r = admin_client.post(f"/ui/api/settings/links/{keyed}/copy-key")
    assert r.status_code == 200, r.text
    now = [1000.0]
    server.copies.clock = lambda: now[0]
    r = jane.post(f"/ui/api/linked/{keyed}/unlock", json={"words": " ".join(r.json()["words"])})
    assert r.status_code == 200, r.text
    now[0] = 1600.0
    size, receipts = copies.size(server, keyed)
    assert size > 0

    for _ in range(2):
        got = _links(admin_client)
        assert got[keyed]["linkedCopy"] == {
            "keyMadeAt": _iso(T0),
            "keyMadeBy": "Ada Admin",
            "sizeBytes": size,
            "receipts": receipts,
            "items": 2,
            "waiting": 0,
            "unlocked": True,
            "unlockedBy": "Jane",
            "unlockedAt": _iso(T0),
            "locksInSeconds": 60 * 60 - 600,
        }
        assert got[bare]["linkedCopy"] == {
            "keyMadeAt": None,
            "keyMadeBy": None,
            "sizeBytes": 0,
            "receipts": 0,
            "items": 1,
            "waiting": 0,
            "unlocked": False,
            "unlockedBy": None,
            "unlockedAt": None,
            "locksInSeconds": None,
        }


def test_a_links_copy_is_shown_while_it_is_active_or_paused(server, admin_client, fixed):
    """S11.7: an active or a paused link has its copy; a pending or an ended one has none."""
    made = {state: _link(server, [], state) for state in ("active", "paused", "pending", "ended")}
    got = _links(admin_client)
    shown = {state: got[link_id]["linkedCopy"] for state, link_id in made.items()}
    assert {state: copy is not None for state, copy in shown.items()} == {
        "active": True,
        "paused": True,
        "pending": False,
        "ended": False,
    }


def test_what_a_link_brings_in_is_listed_oldest_share_first_naming_its_people(
    server, admin_client, fixed
):
    """S11.7: the shares a link brings in, as an admin here sees them: each one's kind, owner,
    date, the people here it names (by name, in order) and whether it includes receipts, the
    oldest share first, whatever order the store gives them in."""
    make_user(server, "jane")
    make_user(server, "john")
    me, him = _id_of(sign_in(server, "jane")), _id_of(sign_in(server, "john"))
    day = dt.timedelta(days=1)
    link_id = _link(server, [(T0, [me, him]), (T0 - 2 * day, [me]), (T0 - day, [])])

    def incoming():
        return _links(admin_client)[link_id]["incoming"]

    want = [
        {"kind": "account", "ownerName": "Owner 1", "sharedAt": _iso(T0 - 2 * day),
         "names": ["Jane"], "includeReceipts": False},
        {"kind": "account", "ownerName": "Owner 2", "sharedAt": _iso(T0 - day),
         "names": [], "includeReceipts": False},
        {"kind": "account", "ownerName": "Owner 0", "sharedAt": _iso(T0),
         "names": ["Jane", "John"], "includeReceipts": True},
    ]  # fmt: skip
    for reverse in ("ON", "OFF"):
        # SQLite's rows turned round where a query asks no order, then as it gives them.
        def order(conn, reverse=reverse):
            conn.exec_driver_sql(f"PRAGMA reverse_unordered_selects = {reverse}")

        event.listen(server.db.engine, "begin", order)
        try:
            assert incoming() == want, reverse
        finally:
            event.remove(server.db.engine, "begin", order)


def _directory(s, link_id: str, *names: str) -> dict[str, User]:
    """The peer's users as its directory names them, kept here as remote users by name."""
    from moolakata.links import manage

    users = [{"id": n.lower(), "displayName": n} for n in names]
    manage.apply_directory(s, s.get(Link, link_id), {"users": users})
    return {u.displayName: u for u in s.scalars(select(User).where(User.linkId == link_id))}


def _share(s, kind: str, target: str, user: User, at: dt.datetime, receipts=False) -> None:
    from moolakata.store.entities.sharing import SHARE_ENTITIES
    from moolakata.store.tables.shares import CLASSES, SHARES

    s.add(SHARE_ENTITIES[kind](id=ids.new_id(SHARES[kind].info["prefix"]), targetId=target,
                               accessClassId=CLASSES["read"], userId=user.id, createdAt=at,
                               includeReceipts=receipts))  # fmt: skip


def test_what_a_link_sends_is_one_entry_per_item_naming_its_live_people_there(
    server, admin_client, fixed
):
    """S11.7, S11.3: what flows out over a link, as its admin sees it: one entry per item shared
    with the link's people who aren't removed there, its kind, its owner here (none for an item
    no one owns), when it was first shared with them, those people by name, and whether any of
    their shares includes receipts; the oldest share first. A share with someone here, with
    another link's people or with someone the peer removed isn't sent, nor one of an item since
    deleted, wherever it falls among the others."""
    from moolakata.store.entities.accounts import Account
    from moolakata.store.entities.education import Person

    make_user(server, "jane")
    make_user(server, "bob")
    ours, theirs = _link(server, []), _link(server, [])
    hour = dt.timedelta(hours=1)
    with server.db.tx(unscoped="test") as s:
        jane, bob = (
            s.scalars(select(User).where(User.username == n)).one() for n in ("jane", "bob")
        )
        _directory(s, ours, "Bart", "Lisa", "Maggie")
        remote = _directory(s, ours, "Bart", "Lisa")  # Maggie removed there
        bart, lisa = remote["Bart"], remote["Lisa"]
        patty = _directory(s, theirs, "Patty")["Patty"]

        def account(name: str, deleted: bool = False) -> str:
            a = Account(id=ids.new_id("Acct"), ownerId=jane.id, name=name, type="checking")
            if deleted:
                a.mark_deleted(None)
            s.add(a)
            return a.id

        checking, savings = account("Checking"), account("Savings")
        # A person no user owns, as a user's own person is (S10.10.1).
        abe = Person(id=ids.new_id("Persn"), name="Abe", sex="male")
        s.add(abe)
        s.flush()
        _share(s, "account", account("Closed", deleted=True), bart, T0 - 4 * hour)
        _share(s, "account", checking, bart, T0 - 3 * hour)
        _share(s, "account", checking, bob, T0 - 3 * hour)  # someone here
        _share(s, "account", checking, lisa, T0 - 2 * hour, receipts=True)
        _share(s, "account", savings, patty, T0 - 3 * hour)  # the other link's
        _share(s, "account", account("Maggie's"), remote["Maggie"], T0 - 3 * hour)
        _share(s, "account", savings, bart, T0 - hour)
        _share(s, "person", abe.id, lisa, T0)

    assert _links(admin_client)[ours]["outgoing"] == [
        {"kind": "account", "ownerName": "Jane", "sharedAt": _iso(T0 - 3 * hour),
         "names": ["Bart", "Lisa"], "includeReceipts": True},
        {"kind": "account", "ownerName": "Jane", "sharedAt": _iso(T0 - hour),
         "names": ["Bart"], "includeReceipts": False},
        {"kind": "person", "ownerName": "", "sharedAt": _iso(T0),
         "names": ["Lisa"], "includeReceipts": False},
    ]  # fmt: skip
