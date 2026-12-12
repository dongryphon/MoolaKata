# Lane 29 progress (gifts, H1.29)

## Batch 1

Files: `web/server/tests/test_gifts_plans.py` (new).

Counts: killed 36, standing 0, queued 9, bug 0, still left 0 (45).

Queued:
- `moolakata.gifts.x_plan_by_id__mutmut_1` equivalent: `need`'s default "read" is only ever compared with "write"; any other string reads the same.
- `moolakata.gifts.x_plan_by_id__mutmut_2` equivalent: as `_1` ("READ").
- `moolakata.gifts.x__cash_given__mutmut_7` equivalent: `.join(Transaction, None)`: SQLAlchemy infers the same ON from the one foreign key (Transaction.accountId).
- `moolakata.gifts.x__cash_given__mutmut_9` equivalent: as `_7` (`.join(Transaction, )`).
- `moolakata.gifts.x__cash_given__mutmut_27` equivalent: `.outerjoin(GiftPlan, None)`: inferred from the one foreign key (Gift.planId), the same ON.
- `moolakata.gifts.x__cash_given__mutmut_29` equivalent: as `_27` (`.outerjoin(GiftPlan, )`).
- `moolakata.gifts.x__cash_given__mutmut_50` equivalent: unread text (the `unscoped=` reason).
- `moolakata.gifts.x__cash_given__mutmut_51` equivalent: unread text (the `unscoped=` reason).
- `moolakata.ui.gifts.x__left_out__mutmut_1` equivalent: the early return only saves work: with no groups the loop adds nothing, with no receivers no group names anyone, so `[]` either way.

Notes: `plan_by_id` (14, 24, 25, 28-38) is killed by a direct test with an unscoped session (the access check alone; the standing kind's test). `budgets_of` 11 and `_left_out` 22 are killed through a real path read as the server: the save's answer to a giver who has just left the plan (`_plan_read`'s `as_server` branch). `_cash_given` 21 (a gift live in a deleted plan) uses a hand-made row (note 22: deleting a plan deletes its gifts too, so the filter is a second guard); 5 (a deleted purchase) goes through the real path (deleting the transaction keeps the gift's link).

Proof: `dongryphon/MoolaKata:48892386197` cancelled part way (my batch 2 dispatch on the same branch cancelled it: the workflow's per-ref concurrency): killed 26, survived 5 (the queued ones above), not run 14. The 14 not run go into batch 3's proof names.

Doubts: none.

## Batch 2

Files: `web/server/tests/test_gifts_plans.py`.

Counts: killed 31, standing 0, queued 5, bug 0, still left 0 (36).

Queued:
- `moolakata.ui.gifts.x_plans_view__mutmut_23` remove: `plan_row`'s `c` parameter is never read (equivalent as it stands).
- `moolakata.ui.gifts.x__plan_values__mutmut_188` remove: `not_of_kind` refuses a holiday on any other occasion first (R3.11), so `body.holiday` is None there and the `kind == "holiday"` conditional restates it (note 7).
- `moolakata.ui.gifts.x__plan_values__mutmut_202` remove: as `_188`, the month (refused on any occasion but custom).
- `moolakata.ui.gifts.x__plan_values__mutmut_209` remove: as `_188`, the day.
- `moolakata.ui.gifts.x__plan_values__mutmut_216` remove: as `_188`, the year.

Notes: `_plan_values` is tested directly (note 2): every refusal with its words (R3.7), and each bound accepted (a 60-character name, January and December, 1900 and 2126).

Proof: `dongryphon/MoolaKata:48898779873`: killed 31, survived 5 (the queued ones above).

Doubts: none.

## Batch 3

Files: `web/server/tests/test_gifts_plans.py`.

Counts: killed 62, standing 0, queued 5, bug 0, still left 0 (67).

Queued:
- `moolakata.ui.gifts.x__plan_sets__mutmut_117` remove: on an update `kept` is `_plan_current`'s, which always holds "receivers", so the `[]` default of `kept.get("receivers", [])` is never used.
- `moolakata.ui.gifts.x__plan_sets__mutmut_119` remove: as `_117`.
- `moolakata.ui.gifts.x__plan_sets__mutmut_131` equivalent: the gifts-in-the-plan query read scoped (`unscoped=None`) sees the same rows: the caller is a giver, who sees every live gift in the plan.
- `moolakata.ui.gifts.x__plan_sets__mutmut_148` equivalent: unread text (the `unscoped=` reason).
- `moolakata.ui.gifts.x__plan_sets__mutmut_149` equivalent: unread text (the `unscoped=` reason).
- Beside the killed `_plan_sets` 5, 9, 10 (counted killed, note 3): remove: the "a receiver the plan names already stays" check can't matter through the save: a plan's receivers are always readable by its givers (S10.10.2), so `people.readable` already passes them. Killed by a direct test with an unscoped session.

Notes: `_plan_sets` 13 (`readable(...) or True`) is the standing kind's access check, killed by the same direct test with an unscoped session. 252 (an inactive group) is killed through an admin's save: an admin's session sees inactive groups, a local user's doesn't. The 51-receiver test uses made-up person ids (each refused as not found, beside the count): no 51 real people needed.

Proof: `dongryphon/MoolaKata:48904660101` (batch 3's names and batch 1's 14 not run): batch 3 killed 62, survived 5 (the queued ones above); batch 1's 14: killed 10, survived 4 (`_cash_given` 27, 29, 50, 51, queued in batch 1). With the cancelled run, every batch 1 kill is shown.

Doubts: none.
