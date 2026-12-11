"""Gift plans read and worked out (requirements S7.7, S7.8): a plan found only by those who may,
its own fields and the sets it names, its spending per year against its budgets, the money a
user gave each person, and what a giver who leaves is answered with."""

from decimal import Decimal

import pytest
from conftest import make_user, sign_in
from edits import change, make, remove, saved
from test_accounts import add, new_account
from test_gift_edges import _linked
from test_gift_plan_save import doe, frozen, gift, person, plan, plans, read, uid
from test_gifts import _delete

from moolakata import clock, gifts
from moolakata.errors import Problem

__all__ = ["doe", "frozen"]  # the fixtures, used by name


# ---- A plan and the sets it names (S7.7.1, S7.7.5, S7.8.5, S7.8.6) ----


def test_a_plans_own_fields_are_read_as_saved(doe):
    """S7.7.1: a holiday plan's holiday, a custom plan's name, its date and the year it began."""
    xmas = plan(doe.jane, [doe.lisa], "holiday", holiday="christmas")
    grad = plan(doe.jane, [doe.lisa], "custom", name="Graduation", month=6, day=1, year=2027)
    own = ("occasion", "holiday", "name", "month", "day", "year")
    assert [tuple(read(doe.jane, p["id"])[f] for f in own) for p in (xmas, grad)] == [
        ("holiday", "christmas", None, None, None, None),
        ("custom", None, "Graduation", 6, 1, 2027),
    ]


def test_a_past_plan_names_its_deleted_receivers_in_order(doe):
    """S7.8.6, S10.10.7: a plan whose receivers were all deleted is a past plan, named by them
    as they were, by name."""
    p = plan(doe.jane, [doe.lisa, doe.bart], "holiday", holiday="christmas")
    _delete(doe.jane, doe.lisa)
    _delete(doe.jane, doe.bart)
    x = read(doe.jane, p["id"])
    assert (x["past"], x["title"], [(r["name"], r["deleted"]) for r in x["people"]]) == (
        True,
        "Christmas: Bart Doe (deleted) and Lisa Doe (deleted)",
        [("Bart Doe", True), ("Lisa Doe", True)],
    )


def test_a_plan_is_found_by_its_readers_and_changed_only_by_its_givers(doe):
    """S7.7.5, S7.8.5: John doesn't give in Jane's plan, so it is not found for him; Ann, a
    linked reader, reads it but may not change it. Read as the server, so that the access
    check alone, not the session's scoping, says so."""
    there = _linked(doe.server, "ann")
    p = plan(doe.jane, [doe.lisa], readers=[there["ann"]])
    with doe.server.db.read(unscoped="test: the access check alone") as s:
        assert gifts.plan_by_id(s, doe.jane_id, p["id"], "write").id == p["id"]
        assert gifts.plan_by_id(s, there["ann"], p["id"]).id == p["id"]
        for who, need in ((doe.john_id, "read"), (there["ann"], "write")):
            with pytest.raises(Problem) as e:
                gifts.plan_by_id(s, who, p["id"], need)
            assert (e.value.status, e.value.code, e.value.detail) == (404, "not-found", "Not found")


def test_a_giver_group_leaves_out_only_its_own_members_who_receive(doe, admin_client):
    """S7.8.5: Family holds John, whose birthday it is, so the plan says it leaves him out;
    Cousins doesn't hold him. Once he has left Family it leaves no one out, in the answer to a
    giver who has just left the plan too (read as the server, S7.7.5)."""
    make_user(doe.server, "dave", sex="male")
    dave = sign_in(doe.server, "dave")
    dave_id = uid(dave)
    fam = make(admin_client, "Group", name="Family", memberIds=[doe.jane_id, doe.john_id])
    cousins = make(admin_client, "Group", name="Cousins", memberIds=[doe.jane_id])
    fam, cousins = fam.json()["id"], cousins.json()["id"]
    p = plan(doe.jane, [doe.john_p], givers=[doe.jane_id, dave_id], giverGroups=[fam, cousins])
    assert p["groupsLeaveOut"] == [{"groupId": fam, "names": ["John"]}]
    g = next(x for x in admin_client.get("/ui/api/groups").json()["items"] if x["id"] == fam)
    saved(change(admin_client, "Group", g, memberIds={"add": [], "remove": [doe.john_id]}))
    left = saved(change(dave, "GfPln", read(dave, p["id"]), givers=[doe.jane_id]))
    assert (left["givers"], left["groupsLeaveOut"]) == ([doe.jane_id], [])


def test_a_giver_who_leaves_is_answered_with_the_plans_live_budgets(doe):
    """S7.7.4, S7.7.5: John leaves; the answer, read as the server, holds the budget still set
    (2025's), never the one deleted since (2026's)."""
    p = plan(doe.jane, [doe.lisa], givers=[doe.jane_id, doe.john_id], budget="100",
             budgetYear=2025)  # fmt: skip
    later = make(doe.jane, "GfBdg", planId=p["id"], year=2026, amount="300")
    assert remove(doe.jane, "GfBdg", later.json()).status_code == 200
    left = saved(change(doe.john, "GfPln", read(doe.john, p["id"]), givers=[doe.jane_id]))
    assert ([(b["year"], b["amount"]) for b in left["budgets"]], left["budget"]) == (
        [(2025, "100.00")],
        "100.00",
    )


# ---- Its spending per year (S7.8.4) ----


def test_a_plans_years_count_its_spent_gifts_shared_among_their_people(doe):
    """S7.8.4: per year, every gift bought or given in the plan with a cost, its cost shared
    among its people; a year only for such a gift or a budget, and this one. A gift planned,
    one with no cost, and a direct one for a receiver count nowhere here. Bart, deleted since,
    shows only in the year something was spent on him (S7.8.6)."""
    p = plan(doe.jane, [doe.lisa, doe.bart], "holiday", holiday="christmas")
    inside = {"planId": p["id"], "status": "given"}
    gift(doe.jane, **inside, people=[doe.lisa], occasionYear=2026, cost="40")
    gift(doe.jane, **inside, people=[doe.lisa], occasionYear=2026, cost="60", description="B")
    gift(doe.jane, **inside, people=[doe.lisa, doe.bart], occasionYear=2027, cost="30")
    gift(doe.jane, **{**inside, "status": "planned"}, people=[doe.lisa], occasionYear=2030,
         cost="999")  # fmt: skip
    gift(doe.jane, **inside, people=[doe.lisa], occasionYear=2031)
    gift(doe.jane, people=[doe.lisa], status="given", occasionYear=2028, cost="5")
    _delete(doe.jane, doe.bart)
    years = doe.jane.get(f"/ui/api/gift-plans/{p['id']}/years").json()["items"]
    got = [(y["year"], y["spent"], y["budget"], [(r["person"]["name"], r["spent"])
            for r in y["receivers"]]) for y in years]  # fmt: skip
    assert got == [
        (2026, "100.00", None, [("Lisa Doe", "100.00")]),
        (2027, "30.00", None, [("Lisa Doe", "15.00"), ("Bart Doe", "15.00")]),
    ]


# ---- The money a user gave (S7.8.7) ----


def test_the_cash_a_user_gave_is_their_own_spent_cash_gifts_of_the_year_shared_out(doe):
    """S7.8.7: Jane's cash gifts bought or given in 2026 with a cost, shared among their people
    and summed per person, in a plan or direct; not one planned, last year's, deleted, or in a
    plan deleted. A cash gift paid from her account is hers whoever made it, until that
    purchase is deleted: then it is its maker's."""
    card = new_account(doe.jane, name="Checking", type="checking")
    from edits import share

    assert share(doe.jane, "account", card["id"], users={doe.john_id: "write"}).status_code == 200
    t = add(doe.jane, card["id"], "-1000.00", "2026-10-01", payee="Cheque")
    cash = {"cash": True, "status": "given", "occasionYear": 2026}
    xmas = plan(doe.jane, [doe.lisa, doe.bart], "holiday", holiday="christmas",
                givers=[doe.jane_id, doe.john_id])  # fmt: skip
    # Two more live plans: a gift is in its own plan alone.
    plan(doe.jane, [doe.lisa])
    plan(doe.jane, [doe.bart])
    gone = plan(doe.jane, [doe.lisa], "custom", name="Recital", month=5, day=1)
    gift(doe.jane, **cash, people=[doe.lisa], cost="100")
    gift(doe.jane, **cash, people=[doe.lisa], cost="50")
    gift(doe.jane, **cash, people=[doe.lisa, doe.bart], cost="30")
    gift(doe.jane, **cash, planId=xmas["id"], people=[doe.lisa], cost="200")
    gift(doe.jane, **{**cash, "status": "planned"}, people=[doe.bart], cost="1000")
    gift(doe.jane, **{**cash, "status": "bought"}, people=[doe.bart])
    gift(doe.jane, **{**cash, "occasionYear": 2025}, people=[doe.bart], cost="7")
    dropped = gift(doe.jane, **cash, people=[doe.bart], cost="500")
    assert remove(doe.jane, "Gift", dropped).status_code == 200
    gift(doe.jane, **cash, planId=gone["id"], people=[doe.lisa], cost="300")
    gift(doe.john, **cash, planId=xmas["id"], people=[doe.bart], cost="1000",
         transactionId=t["id"])  # fmt: skip
    # A plan deleted while a gift in it is not: nothing deletes one so, so it is made by hand.
    from moolakata.store.entities.education import GiftPlan

    with doe.server.db.tx(unscoped="test: a plan deleted alone") as s:
        s.get(GiftPlan, gone["id"]).mark_deleted(doe.jane_id, clock.now())

    def given(user_id):
        with doe.server.db.read(user=user_id) as s:
            out = dict(gifts._cash_given(s, user_id, 2026))
        assert all(type(v) is Decimal for v in out.values())
        return out

    assert given(doe.jane_id) == {doe.lisa: Decimal("365"), doe.bart: Decimal("1015")}
    assert given(doe.john_id) == {}
    items = doe.jane.get("/ui/api/transactions", params={"account": card["id"]}).json()["items"]
    assert remove(doe.jane, "Txn", next(x for x in items if x["id"] == t["id"])).status_code == 200
    assert given(doe.jane_id) == {doe.lisa: Decimal("365"), doe.bart: Decimal("15")}
    assert given(doe.john_id) == {doe.bart: Decimal("1000")}


def test_a_plans_row_holds_each_budget_and_this_years_spending(doe):
    """S7.7.4, S7.8.4: the plan's budget and each receiver's, as set; this year's spending is
    every gift bought or given in it this year, summed."""
    p = plan(doe.jane, [doe.lisa, doe.bart], "holiday", holiday="christmas", budget="400",
             budgets=[{"personId": doe.lisa, "amount": "250"}])  # fmt: skip
    inside = {"planId": p["id"], "people": [doe.lisa], "status": "given"}
    gift(doe.jane, **inside, occasionYear=2026, cost="40")
    gift(doe.jane, **{**inside, "status": "bought"}, occasionYear=2026, cost="60")
    gift(doe.jane, **inside, occasionYear=2025, cost="7")
    x = read(doe.jane, p["id"])
    assert {b["personId"]: (b["year"], b["amount"]) for b in x["budgets"]} == {
        None: (2026, "400.00"),
        doe.lisa: (2026, "250.00"),
    }
    assert x["spent"] == "100.00"


def test_plans_are_listed_by_their_next_date_then_undated_then_past(doe):
    """S7.7: the plans with a date first, soonest first, whatever their names; then those
    with none; then the past ones (S7.8.6)."""
    bart = plan(doe.jane, [doe.bart])  # 2 March
    lisa = plan(doe.jane, [doe.lisa])  # 20 October
    undated = plan(doe.jane, [person(doe.jane, "Al Lee", "male")])
    sam = person(doe.jane, "Sam Lee", "male", birthMonth=10, birthDay=12)
    past = plan(doe.jane, [sam])
    _delete(doe.jane, sam)
    assert [x["id"] for x in plans(doe.jane)] == [lisa["id"], bart["id"], undated["id"], past["id"]]


def _plan_refusals(**fields) -> list[tuple]:
    from moolakata.ui import gifts as ui

    body = ui.PlanRecord(
        **{"occasion": "custom", "name": "Recital", "month": 5, "day": 2, **fields}
    )
    with pytest.raises(Problem) as e:
        ui._plan_values(None, body)
    return [(x.field, x.code, x.message) for x in e.value.errors]


@pytest.mark.parametrize(
    ("fields", "errors"),
    [
        (
            {"occasion": "holiday", "holiday": "lent", "name": None, "month": None, "day": None},
            [("holiday", "holiday-invalid", "One of the holidays.")],
        ),
        ({"name": "x" * 61}, [("name", "name-missing", "What the occasion is, up to 60.")]),
        ({"name": "Two\nlines"}, [("name", "name-invalid", "ONE_LINE")]),
        ({"month": 0}, [("month", "date-invalid", "A month and a day.")]),
        ({"month": 4, "day": 31}, [("day", "day-invalid", "A day its month has.")]),
        ({"year": 1899}, [("year", "year-invalid", "A year from 1900 to 2126.")]),
        ({"leadDays": 121}, [("leadDays", "lead-invalid", "0 to 120 days.")]),
    ],
)
def test_a_plans_own_fields_are_refused_at_each_in_words(frozen, fields, errors):
    """R3.7, R3.11, S7.7.1: each refusal at its field, with the words the field shows."""
    from moolakata import people

    want = [(f, code, people.ONE_LINE if m == "ONE_LINE" else m) for f, code, m in errors]
    assert _plan_refusals(**fields) == want


@pytest.mark.parametrize(
    "fields",
    [
        {"name": "x" * 60},
        {"month": 1, "day": 31},
        {"month": 12, "day": 31},
        {"year": 1900},
        {"year": 2126},
    ],
)
def test_a_custom_plans_fields_take_each_bound(frozen, fields):
    """S7.7.1: a name up to 60, any month's last day, a year from 1900 to a hundred on."""
    from moolakata.ui import gifts as ui

    body = {"occasion": "custom", "name": "Recital", "month": 5, "day": 2, **fields}
    assert ui._plan_values(None, ui.PlanRecord(**body)) == {
        "occasion": "custom",
        "holiday": None,
        "name": body["name"],
        "month": body["month"],
        "day": body["day"],
        "year": body.get("year"),
        "leadDays": 14,
        "notes": None,
        "includeReceipts": False,
    }
