# Relay progress: settling mutation survivors, lane 23

Batch 1, area ledger, and batches 2 to 18, area taxes (docs/relay/batch-N.txt): `moolakata/ledger/lots.py`, `moolakata/ledger/performance.py`, `moolakata/ledger/reconcile.py`, `moolakata/ui/accounts.py`, `moolakata/taxes/books.py`, `moolakata/taxes/closed.py`, `moolakata/taxes/exports.py`, `moolakata/ui/taxes.py`, `moolakata/ui/taxpanels.py`; whole functions of about 40 survivors, a function with more a batch of its own, 617 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale ledger's `ui/transactions.py` and taxes's `taxes/panels.py` and `taxes/dependents.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 1

Before the batch, merged MojoKata main (#802 merged; notes 17), a signed merge commit. Notes 25: of the batch's modules only `ledger/lots.py` changed on main since 849031dd (#800: the `Replay` class's fields and `_option`); no function of this batch is among them (`replay`, `_transaction`, `_corporate`, `_cover_short_stock`, `_consume` are the same at both), so nothing is stale.

Files: `web/server/tests/test_lot_rules.py` (added, on plain objects: `test_a_lot_marked_basis_missing_opens_without_one_whatever_cost_it_holds`, `test_a_merger_is_paired_only_by_its_new_leg_never_by_another_kinds_link`, `test_a_transfer_in_opens_its_pairs_lots_on_its_own_instrument`); `web/server/tests/test_ledger.py` (added `test_an_account_is_reconciled_on_its_reconcile_tab_and_a_loan_on_its_overview`); `web/server/tests/test_accounts.py` (added `test_an_account_with_no_transactions_reads_no_change_over_30_days`, `test_a_receivers_count_in_my_totals_read_on_each_account_is_that_accounts_own`, `test_a_change_sets_only_the_fields_its_save_sent` (a direct test of `_change`, notes 22), `test_a_sync_names_only_the_owners_own_live_connection_whatever_session_reads_it` (unscoped session: the standing access-check kind), `test_an_accounts_save_is_refused_to_one_who_only_reads_it_by_the_update_itself` (a direct test of `_account_update` for a read-only sharer, notes 22), with helpers `_connected`, `_changed` and `UNSENT`). No stubs: accounts, shares, counted rows, connectors and connections are real rows.

Counts (46): killed 17, standing 4, queued 25, bug 0, still left 0.

Standing:

- `moolakata.ui.accounts.x__counted_ref__mutmut_8` (line 406, `userId=user_id` dropped): standing: filter: `CountedAccount` is per-user, its access view its user's alone, and `row` runs only in the caller's session (`db.read(user=...)`).
- `moolakata.ui.accounts.x_imports_of__mutmut_6` (line 426, `Import.deleted == false()` dropped): standing: filter: the access views read live records only; called only from `row`, in the caller's session.
- `moolakata.ui.accounts.x__reconciliation_row__mutmut_12` (line 709, `Transaction.deleted == false()` dropped): standing: filter: run in the Reconcile route's `db.read(user=...)` and a save's `db.tx(user=...)`.
- `moolakata.ui.accounts.x__finish__mutmut_28` (line 968, `Transaction.deleted == false()` dropped): standing: filter: run only in a save's `db.tx(user=...)`.

Queued:

- `moolakata.ledger.lots.x_replay__mutmut_58`, `moolakata.ledger.lots.x_replay__mutmut_59` (line 227, the event tag `"txn"` → `"XXtxnXX"` / `"TXN"`): equivalent: the loop tests a tag only for `"snapshot"` and `"settle"`; any other tag is a transaction, so the text is never compared (58 is also the tool's placeholder, notes 13b).
- `moolakata.ledger.lots.x_replay__mutmut_61` (line 229, a snapshot's order 2 → 3): equivalent: transactions sort at 0 or 1 and settlements at 0, so 2 and 3 both put a snapshot at its day's end; the next keys (made, id) decide the same among snapshots.
- `moolakata.ledger.lots.x_replay__mutmut_155`, `moolakata.ledger.lots.x_replay__mutmut_157` (line 274, `lots_by_txn.get(obj.id, [])` → `None`): equivalent: `_transaction` reads `made` only for truth (`if made:`), so None and an empty list are both no lots made.
- `moolakata.ledger.lots.x_replay__mutmut_159` (line 275, `picks_by_sale.get(obj.id, [])` → `None`): equivalent: picks are read only for truth (`"specific" if picks`, `method == "specific" and picks`, `not picks`) and iterated only when truthy.
- `moolakata.ledger.lots.x__transaction__mutmut_119` (line 418, a transfer out's proceeds taken as its amount): equivalent: a transfer out consumes with `realize=False`, so its proceeds reach no disposal (`_unmatched` adds one only when realized) and `moved` carries basis, never proceeds; `amount` is never None on a `Transaction`.
- `moolakata.ledger.lots.x__corporate__mutmut_27` (line 507, `sum(..., ZERO)` → int 0 start): equivalent: an empty sum's int 0 is only compared with 0 (no branch taken either way); a sum of lots is a Decimal either way.
- `moolakata.ledger.lots.x__corporate__mutmut_28` (line 508, `qty > 0` → `>= 0`), `moolakata.ledger.lots.x__corporate__mutmut_45`, `moolakata.ledger.lots.x__corporate__mutmut_46` (line 510, `qty < 0` → `<= 0` / `< 1`): equivalent: they differ only at qty 0 (a positive qty takes the first branch), where `_consume` of 0 takes nothing (its loop stops at once, nothing left unmatched) and `_cover` of 0 closes nothing (its loop breaks at once, nothing left over).
- `moolakata.ledger.lots.x__corporate__mutmut_82` (line 527, `lot.quantity > 0` → `>= 0`): equivalent: carried lots come from `held`, which leaves out lots of no shares; and a lot of 0 would take a boot of 0 and recognize 0 (`max(0, min(0, -basis))`), its basis unchanged.
- `moolakata.ledger.lots.x__cover_short_stock__mutmut_9` (line 643, `x.quantity < 0` → `<= 0`): equivalent: a lot of 0 adds 0 to the short.
- `moolakata.ledger.lots.x__cover_short_stock__mutmut_6` (line 644, the sum's `ZERO` start dropped): equivalent: with no shorts the int 0 makes `cover` 0 and returns at `cover <= 0`; with any, the sum is a Decimal.
- `moolakata.ledger.lots.x__consume__mutmut_16` (line 699, `room`'s sum without `ZERO`): equivalent: `lot.quantity - 0` is the Decimal quantity; with any part planned the sum is a Decimal.
- `moolakata.ledger.lots.x__consume__mutmut_43` (line 713, `left <= 0` → `< 0`): equivalent: at `left == 0` the loop goes on, but each lot's take is `min(0, room) = 0`, which plans nothing; only the loop's length differs.
- `moolakata.ledger.lots.x__consume__mutmut_68`, `moolakata.ledger.lots.x__consume__mutmut_73` (lines 722, 723, the pool's sums without `ZERO`): equivalent: the branch runs only with `held` non-empty, so both sums are Decimals either way.
- `moolakata.ledger.performance.x_annualise__mutmut_14` (line 50, `r > -1` → `>= -1`): equivalent: at exactly -1 the formula gives `Decimal("-1.0")`, equal to `Decimal(-1)`; the only reader, `figures.period_returns` through `fmt_rate`, shows both as `-100.00`.
- `moolakata.ledger.reconcile.x_duplicates__mutmut_25`, `moolakata.ledger.reconcile.x_duplicates__mutmut_26`, `moolakata.ledger.reconcile.x_duplicates__mutmut_27` (line 96, the file-id key's tag `"fitId"` → `"XXfitIdXX"` / `"fitid"` / `"FITID"`): equivalent: the tag only keys a two-item group, which no row's four-item key can meet, and is never read back; any tag groups the same.
- `moolakata.ui.accounts.x__reconciliation_row__mutmut_5` (line 715, the sum's `Decimal(0)` start dropped): equivalent: with no cleared rows the int 0 is added to the opening balance, a Decimal, so the total, cleared and difference are the same Decimals.
- `moolakata.ui.accounts.x__recon_update__mutmut_2` (line 982, `_recon_current(None, r)`): equivalent: `_recon_current` reads no `ctx` (its signature is `save.Kind`'s `current`).
- `moolakata.ui.accounts.x__account_update__mutmut_69` (line 1069, `a.updatedAt = None`): equivalent: any value set marks the account written, and the write's stamp (`store/mapping._touch`) sets `updatedAt` to now and moves the version either way. See the doubts.

Also queued, though killed (notes item 3):

- `moolakata.ledger.lots.x_replay__mutmut_140` (line 267, the carried lots' `instrumentId=obj.instrumentId` dropped): shape: `repos.ledger._carried_in` pairs only a transfer out and in of the same instrument, and the lots it took are that instrument's, so the replace sets the value each lot already has. Killed by a carried lot of another instrument. Keep it as the replay's statement, or remove it.
- `moolakata.ledger.lots.x__transaction__mutmut_41` (line 388, `None if lot.basisMissing` → always the cost): shape: every save sets `basisMissing = basis is None`, so a marked lot never holds a cost and the test restates the column. Killed by a hand-made lot holding both. Keep it, or make the two one (a missing basis is a null cost).

Killed by direct tests of a second guard (notes 22), no line queued: `x_replay__mutmut_105` (a merger linked from a non-corporate transaction: no save makes that link), `x__change__mutmut_92`, `_130`, `_166`, `_178`, `_213`, `_248` (`"X" in sent` and "X differs" say the same for every caller, since `sent` is the fields that differ), `x__account_update__mutmut_37`, `_41` (the save's `editable` already asked for write access).

Proof: `dongryphon/MoolaKata:47450193206`, killed 17, survived 21, not run 8, in about 2 hours (queued behind other lanes). Every one counted killed shows killed. The 8 not run (`x_replay__mutmut_58`, `_59`, `_155`, `_157`, `_159`, `x__transaction__mutmut_119`, `x__cover_short_stock__mutmut_6`, `x_imports_of__mutmut_6`) are all queued or standing above; the round's records already show them surviving.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; the unchanged copy passed first, and the copy was deleted after): exactly the 17 counted killed were killed.
- `x__account_update__mutmut_69` (`updatedAt = None`) differs only under a stopped clock at the very moment of the account's last save. There `_touch` sees `now` set to the value it already holds, so the wallet's key change moves no version. `None` always moves it, which is closer to notes 11 ("a wallet's version moves on every key change"). With a real clock, both move it. Queued as equivalent, not a bug.
- `test_a_change_sets_only_the_fields_its_save_sent` states `_change`'s docstring ("the fields `sent` set"). No save of today's sends a record whose unsent fields differ from the account's, so the `in sent` checks and the `!=` checks restate each other. Killed per notes 22 rather than queued `remove:`.
