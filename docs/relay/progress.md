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

## Batch 4

Files: `web/server/tests/test_gifts_plans.py`.

Counts: killed 28, standing 0, queued 3, bug 2, still left 0 (33).

Queued:
- `moolakata.ui.gifts.x__plan_create__mutmut_3` remove: `_plan_values`' `s` parameter is never read.
- `moolakata.ui.gifts.x__plan_update__mutmut_8` remove: as `_plan_create__mutmut_3`.
- `moolakata.ui.gifts.x__plan_create__mutmut_45` equivalent: on create no set row exists yet, so `_put_pairs` takes nothing off and its `by` is never read.
- Beside the killed `_plan_editable` 4, 8, 9, 10 (counted killed, note 3): remove: a linked server's user never signs in here (the User table's `remote` check: no password), so no save has a linked reader as its caller and `plan_by_id`'s "write" can't matter through the save. Killed by a direct test of the rule (a linked reader changes nothing of a plan, S7.8.5).

Bug:
- `moolakata.ui.gifts.x__named_sets__mutmut_45`, `moolakata.ui.gifts.x__named_sets__mutmut_46` bug: `_named_sets` reads users and groups in the saver's scoped session, though its docstring says read as the server: a giver gone inactive is invisible to a local user, so Activity names him "someone" ("Jane changed the givers from Jane, someone to Jane ..."), where R3.14 and S7.8.8 want "John". Read as the server, every id names someone and the "someone" default is dead. Test: `test_a_giver_taken_off_after_they_went_inactive_is_named_in_activity` (xfail strict).

Notes: `_givers_left` 10 and `_ask_leaving` 15 (deleted memberships, deleted gifts) are second guards killed by direct tests with an unscoped session (note 22). `_put_pairs` 17, 21, 23 are killed by the one-save-one-moment rule (note 24, a clock that moves on at every reading) and the who-columns (note 13a): a giver taken off keeps who took them off and when through a later save by another giver.

Proof: `dongryphon/MoolaKata:48911011987` (batches 4, 5 and 6 in one run, so that no dispatch cancels another): batch 4 killed 28, survived 5 (the queued and bug ones above).

Doubts: the `remove:` line for the "write" need (here and in batch 6) rests on a linked server's user never signing in here; if a linked user can reach the save some other way, it is a real check instead and its kills stand as they are.

## Batch 5

Files: `web/server/tests/test_gifts_plans.py`.

Counts: killed 27, standing 0, queued 5, bug 0, still left 0 (32).

Queued:
- `moolakata.ui.gifts.x__plan_read__mutmut_26` equivalent: `as_server(..., None)`: None is as falsy as False, the user's session isn't expired.
- `moolakata.ui.gifts.x__plan_read__mutmut_29` equivalent: `expire` defaulting to True expires the user's session after the answer is already built; nothing reads those records after it in the save.
- `moolakata.ui.gifts.x__plan_read__mutmut_32` equivalent: as `_29` (True).
- `moolakata.ui.gifts.x__plan_read__mutmut_30` equivalent: unread text (the `as_server` reason).
- `moolakata.ui.gifts.x__plan_read__mutmut_31` equivalent: unread text (the `as_server` reason).

Notes: `_plan_delete` 12 (a deleted gift asked about and deleted again) is a second guard, killed by a direct test with an unscoped session (note 22); 46-54 by one save, one moment (note 24).

Proof: `dongryphon/MoolaKata:48911011987` (batches 4, 5 and 6 in one run, so that no dispatch cancels another): batch 5 killed 27, survived 5 (the queued ones above).

Doubts: `_plan_read` 29 and 32 (`expire` True) are queued as equivalent on reading the save: the answer is built before the session is expired. Worth a second look by whoever settles them.

## Batch 6

Files: `web/server/tests/test_gifts_plans.py`.

Counts: killed 44, standing 0, queued 1, bug 0, still left 0 (45).

Queued:
- `moolakata.ui.gifts.x__budget_values__mutmut_83` equivalent: `GiftBudget.personId == None` renders as `IS NULL`, the same as `.is_(None)`.
- Beside the killed `_budget_values` 7, 11, 12, 13 and `_budget_editable` 23, 27, 28, 29 (counted killed, note 3): remove: as batch 4's `_plan_editable` line: no save has a linked reader as its caller.

Notes: `_budget_values` 77 (a deleted budget clashing) and `_budget_editable`'s Problem (9-19) are killed by direct tests with an unscoped session (the scoped session hides deleted budgets); `_set_pairs` 21, 25, 27 by one save, one moment and the who-columns, as `_put_pairs` in batch 4.

Proof: `dongryphon/MoolaKata:48911011987` (batches 4, 5 and 6 in one run, so that no dispatch cancels another): batch 6 killed 44, survived 1 (the queued one above).

Doubts: none.

## Totals

258 survivors: killed 228, standing 0, queued 28, bug 2, still left 0. Every kill is shown by a proof (48892386197 + 48904660101 for batch 1, 48898779873, 48904660101, 48911011987).
