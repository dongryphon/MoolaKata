"""The households that share something with you (requirements S12.10.1, S12.10.3.2): each with
the number of its items naming you, and the colour you chose for its window or, until you
choose, the next one of the palette not yet used."""

import json

from conftest import make_user, sign_in
from edits import create, saved
from sqlalchemy import select

from moolakata import clock, ids
from moolakata.store.entities.links import Link, LinkColour, LinkedItem
from moolakata.ui.linked import PALETTE


def _households(server, n: int, items: dict[int, list[list[str]]]) -> list[str]:
    """`n` active links, by id: `items[i]` the viewers of each item link `i` brings in."""
    link_ids = sorted(ids.new_id("Link") for _ in range(n))
    with server.db.tx(unscoped="test") as s:
        for i, link_id in enumerate(link_ids):
            s.add(Link(id=link_id, state="active", role="joiner", peerName=f"peer-{i}",
                       householdName=f"Home {i}", address=f"https://peer{i}.test",
                       peerKey=f"k{i}".ljust(43, "k")))  # fmt: skip
        s.flush()
        for i, link_id in enumerate(link_ids):
            for k, viewers in enumerate(items[i]):
                s.add(LinkedItem(id=ids.new_id("LItem"), linkId=link_id, remoteId=f"Acct_{k}",
                                 kind="account", ownerName="Candace Doe", sharedAt=clock.now(),
                                 viewers=json.dumps(viewers), createdAt=clock.now()))  # fmt: skip
    return link_ids


def test_each_household_counts_your_items_in_your_colour_the_next_free_one_until_you_choose(
    server,
):
    """S12.10.3.2: a household takes the colour you chose; the others, by link, the next of the
    palette you haven't used, and past the palette's six they start again from its first.
    Each counts only the items that name you."""
    make_user(server, "jane")
    make_user(server, "john")
    jane, john = sign_in(server, "jane"), sign_in(server, "john")
    me = jane.get("/ui/api/session").json()["user"]["id"]
    him = john.get("/ui/api/session").json()["user"]["id"]
    every = {i: [[me]] for i in range(7)}
    links = _households(server, 7, {**every, 0: [[me], [me, him]], 1: [[me], [him]]})
    saved(create(jane, "LkCol", linkId=links[2], colour="amber"))
    with server.db.read(unscoped="test") as s:
        chose = s.scalars(select(LinkColour)).one()
        chose = {"id": chose.id, "version": chose.version}

    got = {
        h["linkId"]: (h["colour"], h["colourId"], h["colourVersion"], h["items"])
        for h in jane.get("/ui/api/linked").json()["items"]
    }
    assert PALETTE == ("teal", "violet", "amber", "rose", "green", "blue")
    assert got == {
        links[0]: ("teal", None, 0, 2),
        links[1]: ("violet", None, 0, 1),
        links[2]: ("amber", chose["id"], chose["version"], 1),
        links[3]: ("rose", None, 0, 1),
        links[4]: ("green", None, 0, 1),
        links[5]: ("blue", None, 0, 1),
        links[6]: ("teal", None, 0, 1),
    }
