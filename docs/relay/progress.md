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

Ruling (coordinator, Dec 4): `moolakata.ui.accounts.x__account_update__mutmut_69` is a bug, not an equivalent: every save moves its record's version, whatever the clock reads (MojoKata/MoolaKata#819, accounts included). bug: under a stopped clock, a save replacing a wallet's keys in the moment of its account's last save moves no version (`_touch` sees `updatedAt` set to the value it holds); `test_accounts.py::test_a_save_changing_only_a_wallets_keys_moves_its_version_whatever_the_clock_reads`, `xfail(strict=True, reason="#819: …")`. It replaces the keys twice: a wallet's first keys also name its node wallet, an account field, which moves the version on its own. On a scratch copy it fails on the code and passes on mutant 69 (so the proof shows it killed); the name is in batch 2's proof names. Batch 1's counts become: killed 17, standing 4, queued 24, bug 1, still left 0.

## Batch 2

Notes 25: neither `taxes/books.py` nor `taxes/closed.py` changed between 849031dd and MojoKata main (242f5840), so nothing is stale. #802 and 53667d31 were in already.

Files: `web/server/tests/test_filed_years.py` (added `test_a_book_closes_its_year_by_a_live_federal_return_filed_and_no_amendment_prepared`, hand-made books and filings in the `unscoped` session, as the commit check reads them, and `test_a_closed_years_question_names_each_years_move_and_why_to_close_an_account_instead`, a direct test of `question` and `refusal`); `web/server/tests/test_taxbooks.py` (added `test_a_documents_reason_names_its_account_as_typed`). No stubs.

Counts (36): killed 18, standing 0, queued 18, bug 0, still left 0.

Queued:

- `moolakata.taxes.books.x_expected__mutmut_176`, `moolakata.taxes.books.x_last_years__mutmut_8`, `moolakata.taxes.books.x_carried_from_last_year__mutmut_9`, `moolakata.taxes.books.x_federal_figures__mutmut_9` (lines 255, 348, 371, 387, `expire=False` → `expire=None`): equivalent: `as_server` reads `expire` only for truth (`if expire:`), and None and False are both false.
- `moolakata.taxes.books.x_expected__mutmut_179`, `moolakata.taxes.books.x_expected__mutmut_182`, `moolakata.taxes.books.x_carried_from_last_year__mutmut_12`, `moolakata.taxes.books.x_carried_from_last_year__mutmut_15` (lines 255, 371, `expire=False` dropped or `True`): equivalent: `expected` and `carried_from_last_year` are reached only from `ui.taxes._detail`, whose session is a fresh server session (`detail`'s `as_server`) that has written nothing; expiring it only makes it read its records again, in the same transaction and the same unscoped view, so every value read is the same. (`last_years`' and `federal_figures`' `True` changes are not survivors: they are reached from other sessions too, `_from_last_year`'s and the panels'.)
- `moolakata.taxes.books.x_expected__mutmut_180`, `_181`, `moolakata.taxes.books.x_last_years__mutmut_12`, `_13`, `moolakata.taxes.books.x_carried_from_last_year__mutmut_13`, `_14`, `moolakata.taxes.books.x_federal_figures__mutmut_13`, `_14` (lines 255, 348, 371, 387, the `as_server` reason's words): equivalent: unread text: `scope_server` only refuses an empty reason and keeps it in `info`; nothing reads it back.
- `moolakata.taxes.closed.x_book_gains__mutmut_4`, `moolakata.taxes.closed.x_book_gains__mutmut_7` (line 61, `form_8949`'s spouse accounts → None / left out): remove: `book_gains` keeps only the rows; the spouses' accounts reach only the review flags (`_option_reviews`, `_short_reviews`, the second result it drops), which never touch a row's gain (a washed loss's adjustment comes from the stored washes over the household). The `panels.spouse_accounts` read there is work nothing uses. A test of a spouse's wash, filing separately, gave the same gains on both, so it was not kept.

Also queued, though killed (notes item 3):

- `moolakata.taxes.closed.x_question__mutmut_1`, `moolakata.taxes.closed.x_refusal__mutmut_1` (lines 83, 94, `account_deleted` defaulting to True): remove: every caller passes it (`ui.save` the ask's `accountDeleted`, `check` its `gone`), so the default is never used. Killed by the direct test calling them without it. Keep the default, or drop it.

Killed: `x_expected__mutmut_152` (an account named with braces: a reason naming no amount is sent as its plain words, not as escaped Said text, S12.3); `x_closing_books__mutmut_8`, `_16`, `_18`, `_27` (a state return filed, a federal 709 in progress beside a filed 1040, one book's amendment beside another closed book, a deleted book; the commit check reads them as the server, so the deleted-book filter is its own, not the access view's); `x__named__mutmut_4`, `_5`, `x__keep_them__mutmut_3`, `_4`, `_6`, `x_question__mutmut_1`, `_8`, `_9`, `x_refusal__mutmut_1`, `_8`, `_9`, `_10`, `_11` (the question's and refusal's whole words, S2.8.2).

Also proved: batch 1's `moolakata.ui.accounts.x__account_update__mutmut_69` (the ruling above; its xfail test passes on it, so it should show killed).

Proof: `dongryphon/MoolaKata:47465327632`, killed 19, survived 18 (about an hour). Every one counted killed shows killed, batch 1's `x__account_update__mutmut_69` among them; the 18 that survived are the 18 queued above.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes item 1; the unchanged copy passed first, the copy deleted after): exactly the 18 counted killed were killed.
- `x_closing_books__mutmut_16` is killed by a federal Form 709 in progress beside a filed 1040. A filing's form is free text, so a second federal return that amends nothing is a shape the saves allow; if the owner means a book to hold one federal return and its amendments only, it becomes `shape:`.
- The `expire=True` changes for `expected` and `carried_from_last_year` are queued as equivalent because their only caller's session (`_detail`'s) has written nothing. A future caller from a session holding its own unsaved changes would make them matter; the owner may prefer `expire=False` gone from these read-only helpers or kept as the safe statement.

## Batch 3

Notes 25: `taxes/closed.py` is the same at 849031dd and MojoKata main (242f5840), so nothing is stale.

Files: `web/server/tests/test_filed_years.py` (added `test_a_books_closing_return_is_its_latest_amendment_filed_else_its_latest_original` and `test_a_write_works_out_every_closed_book_it_touched_or_its_household_files`, hand-made books, filings and filers in the `unscoped` session, as the commit check reads them; `test_a_writes_households_are_each_owners_and_each_married_persons_with_their_spouses`, a direct test of `_households` on the World's household plus Carol; `test_a_difference_from_the_gains_as_filed_is_by_account_after_the_books_own_changes`, `unexplained` on the World's filed book with hand-made changes (its own, another book's, a deleted one); `test_a_closed_years_question_offers_the_button_its_write_named`, a user's write in a session that set `label`, or none). No stubs.

Counts (25): killed 22, standing 0, queued 3, bug 0, still left 0.

Queued:

- `moolakata.taxes.closed.x__keep_as_filed__mutmut_24`, `_26`, `_27` (line 179, `json.dumps(kept, sort_keys=True)` → `None` / dropped / `False`): equivalent: only the top-level key order of the stored `filedGains` text changes (`gains` is sorted already, `changes` a sorted list), and its one reader, `as_filed`, reads it with `json.loads`; no route sends the column.

Also queued, though killed (notes item 3):

- `moolakata.taxes.closed.x_closing_filing__mutmut_26` (line 120, `max`'s `default=None` dropped): remove: `closing_filing` is reached only for a closing book (`unexplained` asks `closing_books` first; `_keep_as_filed` runs for affected books, all closing), which has a federal return filed, so the default, and `as_filed`'s `f is None`, are never used. Killed by the direct test of a book with nothing filed. Keep them, or drop both.
- `moolakata.taxes.closed.x_label__mutmut_1` (line 189, `s.info[LABEL] = None`): shape: `label`'s callers, the statement and brokerage reviews' saves (`ui/imports.py`), can't move a filed year's gains: a statement's rows are deposits and withdrawals (bank transactions, which `_moves_gains` skips), a brokerage statement's are cash kinds (a dividend's instrument makes no Form 8949 row) and its snapshot takes lots away with no disposal. So *Import anyway* (S2.8.2) never reaches a question today. Killed by a direct write in a session that set it. Keep it as S2.8.2's statement, or drop the label (and the words in S2.8.2).

Killed: `x_closing_filing__mutmut_8`, `_9`, `_10`, `_11`, `_19`, `_23`, `_25`, `_27`, `_28` (another book's, a state, a deleted, an in-progress return; an amendment filed wins whatever its date; the latest by day filed, entered either way round, then the latest entered), `x_unexplained__mutmut_24`, `_34`, `_36` (an account filed and gone, one new since), `x__changes__mutmut_5`, `_6` (another book's change, a deleted change: the code's own filters in a server session; notes 22), `x__households__mutmut_31`, `_32`, `_33`, `_39` (a married person's household through their user), `_45` (two owners' households joined), `x__affected__mutmut_13` (every book a household files, not the first only).

Proof: `dongryphon/MoolaKata:47472836349`, killed 22, survived 3 (about 50 minutes). Every one counted killed shows killed; the 3 that survived are the 3 queued above.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes items 1 and 30; the unchanged copy passed first, the copy deleted after): exactly the 22 counted killed were killed. `x__affected__mutmut_13` first survived a test of two touched books (line 310 is the household's `continue`, not the touched one's); the test now has two books the household files.
- `x_label__mutmut_1`'s `shape:` rests on reading `ui/imports.py` and `ledger/lots.py` (a statement's rows, a snapshot's `_snapshot`), not on a tried import.
- `x_closing_filing__mutmut_19` is killed by an amended return dated before its original: no save refuses that date order. If the owner means an amendment's day to follow its original's, that becomes a refusal to add, and the test stays right either way.
- `closing_filing`'s `f.filedOn or f.createdAt.date()`: a save refuses a filed or accepted return without its day (`filed-on-missing`), so the fallback to the day entered is never used; no survivor of this batch hangs on it.

## Batch 4

Notes 25: `taxes/closed.py`, `taxes/exports.py` and `ui/taxes.py` are the same at 849031dd and MojoKata main (242f5840), so nothing is stale.

Files: `web/server/tests/test_filed_years.py` (added `test_a_routes_refusal_names_the_move_its_amounts_and_to_close_a_deleted_account_instead`, a write in Jane's own `db.tx` deleting an account, as a route outside the save would; `test_a_confirmed_move_is_recorded_on_each_book_it_moved_by_its_writer`, a confirmed write in Jane's `db.tx` moving two filed years, 2024 and 2025, each on its own joint book, read back after the session closed; `test_a_books_unsettled_changes_are_its_own_live_ones_in_the_order_made`, hand-made changes stored out of order, another book's, a settled and a deleted one, in an unscoped session); `web/server/tests/test_taxbooks.py` (added `test_a_book_lists_both_filers_once_one_is_made_inactive`, with helper `_inactive_filer`, and the bug's `test_a_filer_made_inactive_keeps_their_name_on_the_book`, xfail). No stubs.

Counts (36): killed 22, standing 0, queued 13, bug 1, still left 0.

Queued:

- `moolakata.taxes.closed.x_check__mutmut_14`, `_15`, `_61`, `_62`, `_163`, `_164` (lines 325, 342, 374, the `as_server` reasons' words): equivalent: unread text: `scope_server` only refuses an empty reason and keeps it in `info`; nothing reads it back.
- `moolakata.taxes.closed.x_check__mutmut_57`, `_159` (lines 342, 374, `expire=False` → `None`): equivalent: `as_server` reads `expire` only for truth (`if expire:`).
- `moolakata.taxes.exports.x_pdf__mutmut_52` (line 171, `rfind(" ", None, 100)`): equivalent: `str.rfind` takes a start of None as 0.
- `moolakata.taxes.exports.x_pdf__mutmut_59` (line 171, `rfind(" ", 1, 100)`): equivalent: it differs only for a line whose one space before the 100th character is its first, where 0 and -1 are both not past the 40th, so both cut at 100.
- `moolakata.taxes.exports.x__escape__mutmut_7` (`"cp1252"` → `"CP1252"`): equivalent: Python's codec names are case-insensitive.
- `moolakata.ui.taxes.x__filers__mutmut_14` (line 89, a sex not read defaulting to None for ""): equivalent: `couple_key` compares the sex only with `"male"`, and neither is.
- `moolakata.ui.taxes.x__filers__mutmut_24` (line 89, the same default as `"XXXX"`): equivalent: the tool's placeholder (notes 13b), and only `"male"` is compared.

Also queued, though killed (notes item 3):

- `moolakata.taxes.closed.x_check__mutmut_137`, `_139` (line 369, `refusal(by_year, None)` / without `gone`): remove: an account is deleted only through the save (`ui/accounts._account_delete`), which turns the 409 into `question(moves, accountDeleted)` and drops the refusal's words, so a refusal's account-deleted words reach no one today. Killed by a direct write deleting an account in a user's `db.tx`. Keep them as the route's statement (S2.8.2), or pass `False` (with batch 2's `refusal` default).

Bug:

- `moolakata.ui.taxes.x__filers__mutmut_50` (line 92, the name of a filer not read `"?"` → `"XX?XX"`): bug: a filer made inactive is named "?" on their book to the other filer (Jane's list shows "2026 · ? & Jane (joint)"), as her session can't read an inactive user's `User` (`AccessUser` is active users only) nor so their person's sex; R3.14 says a record naming an inactive user keeps showing their name. `test_taxbooks.py::test_a_filer_made_inactive_keeps_their_name_on_the_book`, `xfail(strict=True, reason="mutation bug: a filer made inactive is named '?' on their book to the other filer")`. Once fixed, the `"?"` defaults (lines 90, 92) may be unreachable: then `remove:`.

Killed: `x_check__mutmut_60`, `_162`, `_165` (`expire` left to its default or `True`: what the write made no longer reads once its session closes, `DetachedInstanceError`); `_128` (by batch 3's `test_a_closed_years_question_offers_the_button_its_write_named`; the records predate it); `_137`, `_139`, `_141`, `_142`, `_146` (the refusal's whole words and extra); `_155`, `_180`, `_185` (who made each move, notes 13a); `_167`, `_169` (two books moved in one write: without the key, sorting compares two `TaxBook`s and fails); `x_unsettled__mutmut_7`, `_9`, `_3` (another book's change, a deleted one: the code's own filter, notes 22; oldest first, stored the other way round); `x__filers__mutmut_36`, `_38`, `_47`, `_49` (an inactive filer's name missing: `couple_key` or `Filer` fails, the list answers 500), `_39` (with `"XX?XX"` the unread name sorts after Jane's).

Proof: `dongryphon/MoolaKata:47478543598`, killed 22, survived 9, not run 5 (about an hour and three quarters). Every one counted killed shows killed. The 9 survived and 5 not run (`x_check__mutmut_14`, `_15`, `_57`, `_61`, `_62`) are the 13 queued and the 1 bug above; the round's records already show the not-run ones surviving.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes items 1 and 30; the unchanged copy passed first, the copy deleted after): exactly the 22 counted killed were killed, and `_filers__mutmut_50` survived.
- `x__filers__mutmut_39` is killed by the inactive filer's place, John first. Today that holds because the unread name `"?"` sorts before "jane", not because John's sex is read (it isn't: his person is out of Jane's reach too, so he sorts as one of no known sex). The assertion is the rule (S10.10.7, men first) and stays right once the bug is fixed.
- `test_a_confirmed_move_is_recorded_on_each_book_it_moved_by_its_writer` kills the `expire` changes by reading what the write made after its `db.tx` closed (`DetachedInstanceError` when expired), which is the rule `as_server`'s comment states ("what the request made is still read after its commit"). I didn't find a route that reads its records after its write commits on today's paths, which may be why the round showed them surviving.
- The bug's reach: any reader who isn't an admin, for a book whose other filer was made inactive (Tax › books list, and `_one_a_year`'s refusal, "with ?"). A fix likely reads the filers' names and sex as the server (R3.14: the name and no more).

## Batch 5

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (242f5840), so nothing is stale.

Files: `web/server/tests/test_taxbooks.py` (added `test_a_books_label_is_its_year_and_its_filers_first_names_joint_for_two`, a direct test of `_book_label` on a `TaxBook` and `Filer`s with full names, joint and single; note 33's two items: `#836` added to `test_a_filer_made_inactive_keeps_their_name_on_the_book`'s xfail reason, and added `test_an_amended_return_filed_before_its_original_is_refused_at_its_filing_day`, `xfail(strict=True, reason="walk: … (#842)")`: an amendment filed a day before its original is refused at `filedOn`, one filed the same day saves; it fails today at the 422). No stubs.

Counts (6): killed 4, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__book_label__mutmut_4` (line 98, `split(" ")` → `split(None)`): shape: differs only for a name holding whitespace other than a plain space (a no-break space, an em space, U+2028 or U+0085), which the name check lets through (`people.CONTROL` is ASCII controls only); names are stripped, so a leading space can't happen and a run of spaces gives the same first word. Keep the plain space (a no-break space keeps "Mary Ann" together) and pin it, refuse or normalise such names, or split at any whitespace.
- `moolakata.ui.taxes.x__row__mutmut_7` (line 104, `_book_label(None, …)`): remove: `_book_label` never reads its session parameter `s`.

Killed: `x__book_label__mutmut_5` (a full name labels by its first word), `_9`, `_12`, `_14` (a single filer's book has no " (joint)" and nothing in its place). The World's users have one-word names, which is why the first-word split was never seen.

Proof: `dongryphon/MoolaKata:48238174659`, killed 4, survived 2 (about 40 minutes). Every one counted killed shows killed; the 2 that survived are the 2 queued above.

Doubts:

- Tried each change first on a scratch copy of `src/moolakata` (notes items 1 and 30; the unchanged copy passed and a broken copy failed first, the copy deleted after): exactly the 4 counted killed were killed.
- U+2028 (line separator) and U+0085 (next line) pass the name check though ONE_LINE's words ("on one line") suggest a name with them should be refused; that's the name check's (auth/people), not this lane's, and may be worth an issue.
- #842's test asserts only the refusal's field (`filedOn`), not its code or words, since the walk named neither.

## Batch 6

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main, so nothing is stale.

Files: `web/server/tests/test_taxbooks.py` (added `test_a_new_books_refusals_name_their_field_code_and_words`: years 2015 and 2028 refused and 2016 and 2027 made under the clock's 2026, a book without its maker, a second filer not their spouse, and a second book of a year, each by its field, code and words; `test_a_new_book_keeps_its_magi_and_records_its_making_by_its_maker`: the MAGI typed at making read back, and the one Activity row's kind, actor, subject and owner (notes 13a); `test_a_new_books_filers_and_what_it_copies_from_last_year_carry_one_moment`: under a clock a microsecond on at each reading, the maker's filer row's made and accepted moments and the account row copied from last year's book are one instant (notes 24); and the bug's `test_a_new_book_is_made_in_the_moment_its_filers_are`, xfail; helpers `_ticking`, `_made_from_last_year`). The clock is stubbed through `monkeypatch` (as `test_gifts.py` does); everything else is real rows.

Counts (43): killed 43, standing 0, queued 0, bug 0, still left 0.

Killed: `x__make_book__mutmut_4`, `_5`, `_6`, `_8` (the year's bounds, on and past each), `_9`, `_11`, `_15`, `_16`, `_19`, `_20`, `_21`, `_27`, `_29`, `_33`, `_34`, `_37`, `_38`, `_39`, `_69`, `_71`, `_75`, `_76`, `_79`, `_80`, `_81`, `_85`, `_90`, `_91` (the refusals' fields and words), `_99`, `_106` (the MAGI), `_116`, `_124` (one moment), `_130` to `_133`, `_137` to `_143` (the Activity row).

Bug found beside the batch (not one of its survivors, so outside the counts):

- bug: a new book's own row (`TaxBook.createdAt`, taken when the entity is built) is stamped before the moment `_make_book` reads for its filers and copied rows (`now = clock.now()` after the flush), so under a moving clock one save carries two instants (notes 24). `test_taxbooks.py::test_a_new_book_is_made_in_the_moment_its_filers_are`, `xfail(strict=True, reason="mutation bug: a new book's own row is stamped before the moment its filers and copied rows carry")`.

Proof: `dongryphon/MoolaKata:48244505330`, killed 43 (about 30 minutes). Every one counted killed shows killed.

Doubts:

- Tried each change first on scratch copies of `src/moolakata` (notes items 1 and 30; the unchanged copy passed and a broken copy failed first, the copies deleted after): all 43 were killed.
- The bug's test asserts only the book against its filer. The Activity row (`Activity.createdAt`, also built from its own reading) is a second instant of the same save; I didn't put it in the xfail, not knowing whether notes 24's "everything one save records" takes in the Activity entry. If it does, add it to the same test.
- Also seen, not a survivor: `_make_book` drops `carryoverShareShort` and `carryoverShareLong` sent with a new book (`BookRecord` takes them; only `_book_update` sets them), so a share typed when the book is made is lost without a refusal. It may be a bug (the save answers 200 with nulls) or a field the create form never sends; not tested here.

## Batch 7

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main, so nothing is stale. Notes 36: the walk decisions (#838 to #842, #755) change none of this lane's earlier tests other than #841 item 1, taken in below; nothing earlier was killed only through an old behaviour.

Files: `web/server/tests/test_taxbooks.py`:
- added `test_a_filer_on_a_book_of_the_year_is_refused_naming_its_other_filer_by_first_name`: John, renamed "John Quincy Doe", is named "John" in the refusal's words, with its field and code.
- added `test_a_filers_one_book_a_year_leaves_aside_the_book_it_is_asked_for`: a direct test of `_one_a_year`'s `but` (notes 22: its caller asks only before the filer has accepted).
- added `test_a_joint_book_copies_each_filers_last_year_once_their_live_rows_only`, with helper `_filed_separately`: two 2025 books filed separately, a 2024 book made after them, a row taken off since, and three dependents. The rows are laid out so that a `break` loses an account whichever book or row comes first. That rests on reasoning about the order; I didn't run it under `PRAGMA reverse_unordered_selects`. It also checks each account's own `rowId` and `rowVersion` in this book (or `None`, 0), and the carried dependent's relation.
- added `test_a_copy_from_last_year_names_the_dependents_it_left_out_from_each_book`: a direct test of `_from_last_year` on the joint book with John's acceptance set by hand (notes 3; see the `shape:` line).
- Batch 6's `_made_from_last_year` now also carries Lisa, with her UTMA, from the 2025 book. The one-moment test pins the dependent's copied account row (kills `_54`).
- Rulings: `test_a_new_book_is_made_in_the_moment_its_filers_are` now also asserts the copied dependent's row and the Activity entry, its reason `walk: … (#841)`. Added `test_a_book_made_with_its_carryover_shares_keeps_them`, `xfail(strict=True, reason="walk: a book made with its carryover shares keeps them (#846)")`. Both are outside the counts.

The clock is stubbed through `monkeypatch`; everything else is real rows.

Counts (31): killed 25, standing 0, queued 6, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__one_a_year__mutmut_17` (line 212, `split(" ")` → `split(None)`): shape: as batch 5's `x__book_label__mutmut_4`: it differs only for a name holding whitespace other than a plain space (#843's names).
- `moolakata.ui.taxes.x__one_a_year__mutmut_25`, `_26` (line 213, the `" and "` separator's text): equivalent: a book has at most two filers, so the list of other filers holds one name at most and the separator is never placed.
- `moolakata.ui.taxes.x__from_last_year__mutmut_13`, `_14` (line 226, the `as_server` reason's words): equivalent: unread text.
- `moolakata.ui.taxes.x__acct__mutmut_3` (line 494, `if book_id` → always): remove: every caller (`_detail`'s accounts, left out and addable) passes the book's id, so the `book_id=None` default and the `else None` are never used.

Also queued, though killed (notes item 3):

- `moolakata.ui.taxes.x__from_last_year__mutmut_49` (line 249, `left +=` → `left =`): shape: two of last year's books come only with a joint book, whose copy waits for the second filer, and `accept` drops the names `_from_last_year` returns. Only a single filer's book shows them (the Create toast), and it has one book to copy. Killed by the direct test. Keep it as the function's statement, or see the doubts. This `shape:` line goes once #842 item 3 lands: the accept's answer for a joint book then names the dependents left out (batch 17's xfail), and `_49` is killed through the route.

Killed: `x__one_a_year__mutmut_5`, `_9` (the direct `but` test); `_16`, `_18`, `_19`, `_22`, `_24` (the other filer's first name); `_20`, `_21`, `_23`, `_27`, `_28`, `_29`, `_34`, `_35` (batch 6's single-filer refusal: field, code and words); `x__from_last_year__mutmut_30`, `_31`, `_36`, `x__dependent__mutmut_4`, `x__acct__mutmut_10`, `_11`, `_36` (the joint copy); `x__from_last_year__mutmut_48`, `_54` (one moment); `_49` (the direct names test).

Proof: `dongryphon/MoolaKata:48249818495`, killed 25, survived 6 (about 55 minutes). Every one counted killed shows killed; the 6 that survived are the 6 queued above.

Doubts:

- I tried each change first on scratch copies of `src/moolakata` (notes items 1 and 30). The unchanged copy passed and a broken copy failed first, and the copies were deleted after. Exactly the 25 counted killed were killed.
- A joint book's dependents left out (past a qualifying child's age) are never named to anyone. The copy runs when the second filer accepts, and `accept` returns a `BookRow` without them. S8.14.4 doesn't state the naming; only the Create toast (`web/ui/screens/taxes.js`) shows it, for a single filer's book. If the owner means them named on a joint book too (in the accept's answer, or in Activity), that's a gap, and `_49`'s `shape:` line goes.
- The #841 xfail now also covers the copied dependent's own row (`TaxBookDependent.createdAt`). `dependents.carry_over` builds it without `now`, so it takes its own reading. That code is in `taxes/dependents.py`, which is lane 28's, stale module; the fix may land there.

## Batch 8

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main, so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_a_filings_label_and_its_results_payment_read_as_written`: an original, an amended and a state return's labels; a result paid with a payee, and one with none.
- `test_a_documents_issuer_account_and_filing_read_as_written`: a filed document with its issuer, account and filing, and a received one with none.
- `test_a_federal_return_is_named_federal_whatever_place_it_holds`: a direct test of `_label` on a hand-made federal `Filing` holding a place (notes 22).

No stubs.

Counts (21): killed 18, standing 0, queued 3, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__doc__mutmut_3` (line 507, `if d.accountId` → always), `moolakata.ui.taxes.x__doc__mutmut_10` (line 510, `if d.receiptId` → always), `moolakata.ui.taxes.x__paid__mutmut_3` (line 532, `if t_id` → always): equivalent: `Session.get(X, None)` returns None, so the output is the same. It only warns (SQLAlchemy's `SAWarning`, "fully NULL primary key identity cannot load any object"), and the tests don't turn warnings into errors.

Killed: `x__doc__mutmut_1`, `_2`, `_5`, `_18`, `_19`, `_20`, `_21`, `_37` (a document's issuer, account id and name, filing); `x__label__mutmut_12`, `_14`, `_15` (" (amended)"); `x__label__mutmut_2`, `_8`, `_9` (the direct test of a federal return holding a place: a second guard beside the save's storing no place for one, notes 22, so no line queued); `x__paid__mutmut_19`, `_20`, `_21`, `_22` (the payee, and a payment with none read without a gap).

Proof: `dongryphon/MoolaKata:48258650603`, killed 18, survived 3 (about 30 minutes). Every one counted killed shows killed; the 3 that survived are the 3 queued above.

Doubts:

- I tried each change first on scratch copies of `src/moolakata` (notes items 1, 30 and 37; scratch named `lane-23-b8-*`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 18 counted killed were killed.
- With `-W error::sqlalchemy.exc.SAWarning` the three `get(X, None)` changes are killed by `test_documents_expected_received_and_carried_to_next_year` and the new filing test. If the owner wants SQLAlchemy warnings to fail tests project-wide (pytest's `filterwarnings`), they become killed; that change is outside this lane.
- `x__label__mutmut_2`, `_8` and `_9` count as killed per notes 22. The `"Federal"` branch gives what `jurisdiction.title()` gives for every row a save makes, so it could equally be read as `remove:`.

## Batch 9

Notes 25: `ui/taxes.py` (and `taxes/books.py`) are the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_a_filing_reads_back_as_saved_its_live_payments_by_quarter_and_its_own_documents`: a federal return with every field set, an amendment of it, and a Utah return. It checks each filing's carried figures (some, or none), its live payments only (one deleted), and the documents filed with it.
- `test_a_filings_payments_are_by_quarter_however_the_database_returns_them`: a direct `_filing` read under `PRAGMA reverse_unordered_selects` OFF and ON (notes 16a). The route read alone didn't kill `_3`, because the `filingId` index scan already gave quarter order.
- `test_a_reader_may_add_the_accounts_they_see_that_the_book_neither_counts_nor_leaves_out`: a joint book with Gail's accounts shared to Jane. John added one, then lost sight of it, so it no longer counts. The test checks counted, left out and addable, each with its own row and version or none, and that re-adding updates John's row.
- `test_a_books_carryover_shares_read_back_as_typed`.
- `test_last_years_joint_book_is_named_by_both_its_filers`: compares the two names as a sorted pair (see the doubts).
- `test_an_account_a_book_of_another_year_changes_is_added_to_this_one_too`.
- `test_a_documents_reason_names_its_account_as_typed` (batch 2's) now also checks each expected document's `accountId`.

No stubs.

Coordinator's ruling (#842 item 2, notes 36): `web/server/tests/test_accounts.py`'s `test_a_typed_reinvestment_untyped_is_an_untyped_dividend_and_a_money_markets_is_interest` pinned SWVXX (a money market fund) as interest. It is restated in two tests:
- `test_a_typed_reinvestment_untyped_is_an_untyped_dividend_and_a_sweeps_is_interest`: a `cash`-class sweep's reinvested income is interest, with no dividend type.
- `test_a_money_market_funds_reinvested_income_is_an_ordinary_dividend`: `xfail(strict=True, reason="walk: … (#842)")`. It fails today with ("interest", …, None) where ("dividend", …, "ordinary") is expected.

Neither test is in the counts. The old pin killed changes to `"money-market"` in `ui/transactions._reinvested`'s interest classes (line 1499). Each such change makes a fund's income a dividend, so the strict xfail now kills them (it passes, XPASS strict). None is killed only through the old behaviour, so none becomes `remove:`. They are lane 28's module (stale), not tried here.

Counts (40): killed 35, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__filing__mutmut_84` (line 581, `f.carried or "{}"` → `or "XX{}XX"`): remove: the fallback is never used. `Filing.carried` is NOT NULL with `'{}'` as its default, the entity's default is `"{}"`, and every save writes `_carried_json` (at least `"{}"`). `_filing_current` has the same fallback.
- `moolakata.ui.taxes.x_detail__mutmut_5`, `_6` (line 593, the `as_server` reason's words): equivalent: unread text.
- `moolakata.ui.taxes.x__book_account_filer__mutmut_5`, `_9` (line 675, `books.get(..., "read")` → `None` / left to its default): equivalent: `books.get`'s default is `"read"`, and `{"read": None, …}.get(None, None)` asks no permission, the same as "read".

Killed: `x__filing__mutmut_6`, `_7` (another filing's payment, a deleted one); `_3` (by quarter, in either row order); `_13`, `_16` to `_19`, `_22`, `_24` to `_28`, `_71`, `_73`, `_74` (every field as saved); `_83`, `_85` (carried figures); `_86`, `_90` (each filing's own documents, with their account); `x__detail__mutmut_22`, `_25` to `_27` (addable); `_90`, `_93`, `_102`, `_105` (each account's own row in this book); `_42`, `_43` (carryover shares); `_120` (an expected document's account); `_160`, `_161` (last year's joint filers); `x__book_account_create__mutmut_20` (another year's row doesn't block this book's).

Proof: `dongryphon/MoolaKata:48265333461`, killed 35, survived 5 (about 50 minutes). Every one counted killed shows killed; the 5 that survived are the 5 queued above.

Doubts:

- I tried each change first on a scratch copy of `src/moolakata` (notes 1, 30 and 37; scratch named `lane-23-b9-*`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 35 counted killed were killed.
- Last year's `filers` text joins `ly.filers` in `books.filers` order (by `createdAt`). Both filers' rows of a joint book are one save's and carry one instant (notes 24), so the order is a tie left to row order (notes 16a, #778). The test compares the two names as a sorted pair rather than pin "John and Jane". `reverse_unordered_selects` didn't flip the order here, so I couldn't show the tie failing and wrote no xfail. If the owner wants this text men first, as the book's label is (S10.10.7), that's a rule to state, and the test can then pin it.
- `test_a_reader_may_add_…` rests on S8.14.2's "an added account counts only while the filer who added it can still see it". That is the one way today that an account the reader may add has a live row in the book. A `counted=False` row for an account no filer owns is another such way.

## Batch 10

Coordinator's rulings on batch 9: the order of last year's filers text is commented on #778 (it should follow S10.10.7, as the label does), and the order-free assertion stays. The reversed-order direct read for `_filing` `_3` is right.

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main, so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`. Added `test_a_book_account_change_taken_off_or_never_made_is_not_found`: changing a book's account row that was deleted, and one with an id never made, is refused 404. The test pins the save's error for the record: no field, code `not-found`, words "Not found", and the record's id. No stubs.

Counts (9): killed 7, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__book_account_read__mutmut_10`, `_14` (line 715, `books.get(..., "read")` → `None` / left to its default): equivalent: as batch 9's `_book_account_filer` `_5` and `_9`. `books.get`'s default is `"read"`, and `None` asks no permission either.

Killed: `x__book_account_editable__mutmut_9`, `_10`, `_15` to `_19` (the not-found refusal's code and words).

Proof: `dongryphon/MoolaKata:48274808694`, killed 7, survived 2 (about 25 minutes). Every one counted killed shows killed; the 2 that survived are the 2 queued above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b10-trial`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 7 counted killed were killed.
- The words are the save's generic "Not found", which every missing record of every kind gives. I pinned them because a user sees them (the save's refusal and its title).

## Batch 11

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_a_dependents_refusals_name_their_field_code_and_words`: through the save, a claim neither qualifying child nor relative, months -1 and 13, both at once (two errors, each at its field), a filer as their own dependent, an account the book doesn't count, and a person already on the book, each by its field, code and words; months 0 (a relative) and 12 (a child) kept, on each bound (S8.14.5.1, R3.7).
- `test_a_refused_dependents_problem_is_its_first_refusals_code_and_words`: a direct test of `_dependent_values` on plain values (the claim and months checks read nothing stored): the Problem's status, code and words are its first refusal's, its errors every refusal (`errors.refuse_all`'s rule).

No stubs.

Counts (45): killed 45, standing 0, queued 0, bug 0, still left 0.

Also queued, though killed (notes item 3):

- `moolakata.ui.taxes.x__dependent_values__mutmut_38`, `_39` (line 784, the Problem's own code or words `None`): remove: `_dependent_values`' only callers are the save's `_dep_create` and `_dep_update`, whose `attempt` reads only the refusals' fields when there are any, so the Problem's own code and words are never read. Killed by the direct test. `refuse_all(e)` (errors.py) states the same rule in one line and could replace the `if e: raise Problem(...)` (as lane 11's `_made`, lane 14's `record`).

Killed: `_4`, `_6`, `_10` to `_12`, `_15` to `_17` (claimed-as-invalid's field and words); `_19`, `_20` (months 0 kept); `_24`, `_26`, `_30`, `_31`, `_34` to `_36` (months-invalid's); `_38`, `_39` (the direct test); `_40`, `_44` (every refusal at once, at its field: without the errors the save answers one at no field); `_74`, `_76`, `_80` to `_82`, `_85` to `_87` (dependent-filer's); `_95`, `_97`, `_101` to `_103`, `_106` to `_108` (dependent-twice's); `_116`, `_118`, `_122` to `_124`, `_127` to `_129` (account-not-counted's).

Proof: `dongryphon/MoolaKata:48281168901`, killed 45 (about 25 minutes). Every one counted killed shows killed.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b11-trial`, deleted after). The unchanged copy passed and a broken copy failed first. All 45 were killed.
- Months 0 is kept as the refusal's words state ("From 0 to 12."); S8.14.5.1 names the months but not their range. If the owner means a qualifying child to have lived with the filers at least some months, that's the preparer's call (S8.18), not a check here.

## Batch 12

Notes 25: `ui/taxes.py` and `taxes/books.py` are the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`. Added `test_a_dependent_taken_off_or_never_made_is_not_found_and_a_reader_never_changes_one`. It covers two rules. First, a reader of a book shared to read (S10.3) is refused both a change and a removal of a dependent: 403, no field, code `read-only`, words "This tax book is shared with you to read.", the record's id. The book's owner then makes the same change. Second, a dependent already taken off, and one with an id never made, are refused both a change and a removal: 404, no field, `not-found`, "Not found", the record's id (as batch 10's book-account test). No stubs.

Counts (9): killed 9, standing 0, queued 0, bug 0, still left 0.

Killed: `x__own_dependent__mutmut_9`, `_10`, `_15` to `_19` (the not-found refusal's code and words); `_24`, `_28` (`books.get(..., "write")` → `None` / left to its default "read": a reader's change and removal go through).

Proof: `dongryphon/MoolaKata:48286398126`, killed 9 (about 25 minutes). Every one counted killed shows killed.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b12-trial`, deleted after). The unchanged copy passed and a broken copy failed first. All 9 were killed.

## Batch 13

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale. `_filing_values` is a filing's save, not an every-test function (notes 28, 38), so all 86 changes went in the proof.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_a_filings_refusals_name_their_field_code_and_words`, through the save. It covers:
  - one state return with a blank place, form, progress, filing status, sent-by, result and an 8606 basis for someone not a filer, refused at all seven fields at once;
  - filed and accepted returns with no filing day;
  - an amendment of a deleted filing, of another book's filing and of one never made;
  - a result paid by a deleted transaction and by one never made.

  Each refusal is checked by its field, code and words.
- `test_a_filings_last_choices_and_blank_words_save_as_given`: `rejected`, `paper` and `none` are kept. The preparer and confirmation are trimmed, and blank or left out they are none.
- The bug's `test_a_place_sent_with_a_federal_return_is_refused_at_it`, `xfail(strict=True, reason="mutation bug (#755): …")`.

No stubs.

Counts (86): killed 80, standing 0, queued 3, bug 3, still left 0.

Queued:

- `moolakata.ui.taxes.x__filing_values__mutmut_220`, `_221` (line 858, the Problem's own code or words `None`): remove: refuse_all(e) in place of the raise (notes 39). The save's `attempt` reads only the refusals' fields when there are any.
- `moolakata.ui.taxes.x__filing_values__mutmut_288` (line 870, `body.place or ""` → `or "XXXX"`): remove: the `or ""` fallback is never used. A state or local return with no place is refused at `place` earlier (line 827), and a federal one never reads it.

Bug:

- `moolakata.ui.taxes.x__filing_values__mutmut_285`, `_290`, `_291` (line 870, the place kept for a federal return too): bug: a place sent with a federal return is taken and dropped, not refused at `place` (R3.11, #755; notes 13c). The test is `test_taxbooks.py::test_a_place_sent_with_a_federal_return_is_refused_at_it`, xfail. Once the save refuses it, these three are killed (a kept place would reach the read).

Killed: the refusals' fields and words `_12`, `_20` to `_22`, `_25`, `_27`, `_31` to `_37`, `_50` to `_62`, `_66` to `_79`, `_87` to `_100`, `_110` to `_123`, `_134` to `_145`, `_192` to `_202`. The kept choices `_47`, `_48` (rejected), `_84`, `_85` (paper), `_107`, `_108` (none). Accepted with no filing day `_128`, `_129`. An amendment of a live filing of this book only `_235`, `_239` to `_252`. The result's transaction `_260` to `_273`. The trimmed words and none for blank `_305`, `_307`, `_311`, `_328`, `_330`. (Each range takes only its survivors.)

Proof: `dongryphon/MoolaKata:48292797246`, killed 80, survived 6 (about 35 minutes). Every one counted killed shows killed; the 6 that survived are the 3 queued and the 3 bugs above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b13-trial`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 80 counted killed were killed.
- The xfail asserts only that the refusal is at `place`. #755 names no code or words for the refusal.

## Batch 14

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale.

Files: `web/server/tests/test_taxbooks.py`.

Coordinator's ruling on batch 13: #755's code is `not-of-kind`. `test_a_place_sent_with_a_federal_return_is_refused_at_it` now asserts it with the field.

Added:
- `test_only_an_amended_federal_return_settles_the_edits_made_anyway_by_who_made_it`: an edit made anyway on a filed 2025. A second federal original and a state's amended return each leave it unsettled. A federal 1040-X settles it, with its how, moment and who (notes 13a), read from its `TaxBookChange` row.
- `test_a_filing_taken_off_or_never_made_is_not_found_and_a_reader_never_changes_one`: as batch 12's dependent test, for filings. A reader (S10.3) changes or removes one and gets 403 `read-only`. One taken off, or never made, gets 404 `not-found` "Not found".
- `test_a_documents_filing_and_file_are_checked_and_kept_as_given`. It covers:
  - a filed document with no filing is refused at `filingId` (`filing-missing`, by its words);
  - one filed with a deleted filing, or with another book's filing, gets `filing-unknown`;
  - a file its saver can't see is refused 404;
  - a filed document's filing, account, no issuer and its file taken off read back as given.
- The bug's `test_a_filing_sent_with_a_received_document_is_refused_at_it`, `xfail(strict=True, reason="mutation bug (#755): …")`, asserting `("filingId", "not-of-kind")`.

No stubs.

Counts (33): killed 30, standing 0, queued 2, bug 1, still left 0.

Queued:

- `moolakata.ui.taxes.x__doc_values__mutmut_57`, `_58` (line 926, the Problem's own code or words `None`): remove: refuse_all(e) in place of the raise (notes 39).

Bug:

- `moolakata.ui.taxes.x__doc_values__mutmut_121` (line 940, the filing kept for a received document too): bug: a filing sent with a received document is checked, then taken and dropped, not refused at `filingId` (R3.11, #755). The test is `test_taxbooks.py::test_a_filing_sent_with_a_received_document_is_refused_at_it`, xfail.

Killed:
- `x__amending__mutmut_1` (federal and amended both), `_7` (settled by its maker).
- `x__own_filing__mutmut_9`, `_10`, `_15` to `_19` (not found), `_24`, `_28` (a reader's change).
- `x__doc_values__mutmut_43` to `_55` (filing-missing).
- `_67`, `_69`, `_72`, `_75` (the filing checked, live, of this book).
- `_96`, `_97` (the file checked only when newly given, and taken off).
- `_112`, `_116` (issuer none, account kept).
- `_120`, `_122` to `_124` (a filed document's filing kept).

Each range takes only its survivors.

Proof: `dongryphon/MoolaKata:48300928947`, killed 30, survived 3 (about 33 minutes). Every one counted killed shows killed; the 3 that survived are the 2 queued and the bug above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b14-trial`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 30 counted killed were killed.
- A reader adding an estimated payment to a filing is refused at `filingId` by the save's own check before `_payment_create` reaches `_own_filing`. That `_own_filing` call is then a second guard (notes 22). None of its changes was in this batch, so nothing is listed for it.

## Batch 15

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale. No function of the batch is an every-test one (notes 28, 38), so all 40 went in the proof.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_a_document_taken_off_or_never_made_is_not_found_and_a_reader_never_changes_one`: as batch 14's filing test, for documents. A reader (S10.3) changes or removes one and gets 403 `read-only`; one taken off, or never made, gets 404 `not-found` "Not found", each with the record's id.
- `test_a_filing_stays_in_its_book_and_never_amends_itself`: a change moving a filing to another book, and one making it amend itself, each by its field, code and words.
- `test_a_filing_changed_keeps_the_carried_figures_its_change_did_not_send`: a change sending only who prepared it keeps the figures carried to next year (the save merges the change onto `_filing_current`).
- `test_a_federal_return_changed_into_an_amendment_settles_the_edits_made_anyway`: a federal return made as an original and then changed to amend the filed one settles the edit made anyway, with its how, moment and who (notes 13a).
- `test_a_filings_change_asks_for_write_access_itself`: a direct test of `_filing_update` in a reader's session (notes 22: the save's `_own_filing` refuses the reader first), as batch 1's `_account_update` test.
- `test_a_filing_taken_off_records_who_took_it_off`: `deletedById` (notes 13a).
- `test_a_saved_filing_answers_with_its_own_live_documents`: the save's answer for a changed filing lists the live document filed with it, not one taken off.

No stubs.

Counts (40): killed 39, standing 0, queued 1, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__filing_current__mutmut_4` (line 1021, `f.carried or "{}"` → `or "XX{}XX"`): remove: the fallback is never used, as batch 9's `_filing`'s `_84`: `Filing.carried` is NOT NULL with `'{}'` its default, and every save writes `_carried_json` (at least `"{}"`).

Killed:
- `x__own_doc__mutmut_9`, `_10`, `_15` to `_19` (not found), `_24`, `_28` (a reader's change and removal).
- `x__filing_create__mutmut_16` (a filing made with its result's payment: batch 8's `test_a_filings_label_and_its_results_payment_read_as_written`, which the round's records predate).
- `x__filing_current__mutmut_3`, `_5` (the carried figures kept).
- `x__filing_update__mutmut_3`, `_5`, `_9` to `_11`, `_14` to `_16` (filing-fixed), `_18`, `_20`, `_24` to `_26`, `_29` to `_31` (amends-itself); `_36`, `_40` (the direct test, notes 22, no line queued); `_44`, `_64` to `_66` (changed into an amendment).
- `x__filing_delete__mutmut_1` (who took it off).
- `x__filing_read__mutmut_10`, `_11`, `_12`, `_21` (the save's answer's documents).

Each range takes only its survivors.

Proof: `dongryphon/MoolaKata:48308852806`, killed 39, survived 1 (about 33 minutes). Every one counted killed shows killed; the 1 that survived is the 1 queued above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b15-trial`, deleted after). The unchanged copy passed, and exactly the 39 counted killed failed. `x__filing_create__mutmut_16` survived my new tests alone and was killed by batch 8's test.
- `_filing_update`'s `books.get(..., "write")` is a second guard behind `_own_filing` (the save's `editable`), as `_doc_update`'s second `_own_doc` call is behind `_doc_editable`; both are counted killed per notes 22.

## Batch 16

Coordinator's ruling on batch 15: both doubts ruled as written.

Notes 25: `ui/taxes.py` is the same at 849031dd and MojoKata main (45edfe7c), so nothing is stale. `_payment_values` is a save's, not an every-test function (notes 28, 38), so all 36 went in the proof.

Files: `web/server/tests/test_taxbooks.py`. Added `test_an_estimated_payments_refusals_name_their_field_code_and_words`, through the save. It covers:
- quarter 0 with an amount of -0.01, refused at both fields at once, then quarter 5 and an amount of -100 each alone, each by its field, code and words;
- a transaction taken off, and one never made, refused at `transactionId`;
- quarter 4 with an amount of 0, matched to a live transaction, kept as given (each bound, S8.15).

No stubs.

Counts (36): killed 34, standing 0, queued 2, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__payment_values__mutmut_37`, `_38` (line 1059, the Problem's own code or words `None`): remove: refuse_all(e) in place of the raise (notes 39). The save's `attempt` reads only the refusals' fields when there are any.

Killed:
- `x__payment_values__mutmut_5` (quarter 4 kept), `_8`, `_10`, `_14`, `_15`, `_18`, `_19` (quarter-invalid's field and words).
- `_20`, `_21` (an amount of 0 kept), `_23`, `_25`, `_29`, `_30`, `_33` to `_35` (amount-invalid's field and words).
- `_39`, `_43` (both refusals at once, each at its field).
- `_47`, `_49` (a live transaction found), `_54`, `_56`, `_60` to `_62`, `_65` to `_67` (the not-found refusal's field and words), `_68` to `_73` (the account checked as the saver's).

Each range takes only its survivors.

Proof: `dongryphon/MoolaKata:48316001485`, killed 34, survived 2 (about 28 minutes). Every one counted killed shows killed; the 2 that survived are the 2 queued above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b16-trial`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 34 counted killed were killed.
- Batch 9's `test_a_filing_reads_back_as_saved_…` already makes a quarter-4 payment matched to a transaction, so the round's records (which predate it) may overstate what was left; the new test pins every rule on its own either way.

## Batch 17

Taken over mid-batch from an agent cut off before committing: its uncommitted tests in `test_taxbooks.py` and `test_taxpanels_sales.py` were read, tried and kept, two changed (below).

Notes 25: `ui/taxes.py` and `ui/taxpanels.py` are the same at 849031dd and MojoKata main (dc47ce22), so nothing is stale. No function of the batch is an every-test one (notes 28, 38), so all 40 went in the proof.

Files: `web/server/tests/test_taxbooks.py`. Added:
- `test_an_estimated_payment_changed_to_match_its_transaction_answers_as_itself`: a payment changed to match the transaction that paid it keeps it, and the save answers with the payment by its own id.
- `test_an_estimated_payment_taken_off_or_never_made_is_not_found`: changing or removing one taken off, or one never made, gets 404 `not-found` "Not found" with the record's id (as batch 15's for documents).
- `test_a_book_keeps_its_year_filers_and_whether_it_copied_last_year`: a change of year, filers or `fromLastYear` is refused at that field (`book-fixed`, with its words). A change sending them as they are is kept, with John's own 2026 book beside it.
- `test_a_books_carryover_share_is_zero_or_more`: -0.01 is refused at each share's field (`amount-invalid`, with its words); 0 and 0.50 are kept.
- `test_a_book_shared_to_read_is_never_changed_nor_one_to_write_taken_off`: a reader's change gets 403 `read-only`. A write helper's change saves, but their removal gets 403 `read-only` with its words (I added the words: the store's own write check otherwise refuses it as `write-refused`, so status alone left `_book_delete` `_4` and `_8` alive). The filer's removal records who did it (notes 13a).
- `test_a_dependents_accounts_changed_are_put_on_and_taken_off_in_the_changes_moment`: an account put on and one taken off carry the change's moment.
- `test_a_documents_change_keeps_its_file_unchecked`: a document's file is checked only when newly given (`_doc_update`'s docstring, S9.6). Whoever may change a document writes its file through it (ReceiptAccess's documents rule), so no saved state fails the check. The file is taken off by hand to make one (notes 22: deleting a file a document holds is refused 409). This replaces the earlier agent's helper test, whose premise ("a file they only read") was wrong and which killed nothing.
- Note 40's `test_a_joint_books_answer_names_last_years_dependents_it_left_out`, `xfail(strict=True, reason="walk: … (#842)")`, outside the counts. The accept's answer for a joint book copied from two separate 2025 books names Sam and Tom (past a qualifying child's age). It fails today: `accept` answers a `BookRow` without `dependentsLeftOut`.

`web/server/tests/test_taxpanels_sales.py`: added `test_a_spouse_filing_separately_flags_a_loss_with_their_call_bought`. Jane's own 2026 book flags her DDD loss against John's call bought within 30 days, naming his account (S3.8).

No stubs. One row is made by hand: the deleted receipt, above.

Counts (40): killed 35, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.ui.taxes.x__dep_create__mutmut_19` (line 1211, `_dependent_values(..., record_id)` → `None`): equivalent: on create, the new dependent is added only after the check, and the save's `_new_id` refuses an id already taken. No dependent of the book has the new id, so `d.id != row_id` holds either way.
- `moolakata.ui.taxpanels.x__rows_of__mutmut_5`, `_6` (line 280) and `moolakata.ui.taxpanels.x_build__mutmut_5`, `_6` (line 287), the `as_server` reasons' words: equivalent: unread text.

Also note 36: batch 7's `x__from_last_year__mutmut_49` `shape:` line rested on a joint book's left-out dependents being named to no one. Note 40's decision (#842) names them in the accept's answer, so that line no longer holds. Once the code does it, the xfail above kills `_49` through the route.

Killed:
- `x__payment_editable__mutmut_9`, `_10`, `_15` to `_19` (not found).
- `x__payment_update__mutmut_16` (the transaction checked), `x__payment_read__mutmut_6` (answers by its own id).
- `x__book_editable__mutmut_4`, `_8` (a reader's change).
- `x__book_current__mutmut_3`, `_5` (the book's own filers).
- `x__book_update__mutmut_18`, `_20`, `_26` to `_28` (book-fixed), `_43`, `_44` (a share of 0 kept), `_45`, `_47`, `_53` to `_55` (amount-invalid).
- `x__book_delete__mutmut_4`, `_8` (a helper's removal), `_11` (who took it off).
- `x__dep_update__mutmut_43` (the change's moment).
- `x__doc_create__mutmut_17`, `x__doc_update__mutmut_26`: a filed document's filing checked against its book. Batch 14's `test_a_documents_filing_and_file_are_checked_and_kept_as_given` kills these; the round's records predate it.
- `x__doc_update__mutmut_28`, `_33` (the file kept unchecked).
- `x__rows__mutmut_3`, `_6` (the spouse's accounts).

Each range takes only its survivors.

Proof: `dongryphon/MoolaKata:48326616721`, killed 35, survived 5 (about 33 minutes). Every one counted killed shows killed; the 5 that survived are the 5 queued above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b17-copy`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 35 counted killed were killed.
- A write helper's refused removal of a book reads "This tax book is shared with you to read.", which is odd words for someone who writes to it. I pinned them as the user sees them. A refusal naming what's missing ("Only a filer takes a book off.") may be wanted. If so, the test's words change with it.
- `_doc_update`'s `had` skip matters only for a file its saver can't attach, and no saved state makes one: ReceiptAccess gives the file's write to whoever may change the document, local users only. Counted killed under notes 22, through a hand-made deleted receipt. It could equally be read as `remove:` (the check is unreachable), or as there for linked users if they ever save here.

## Batch 18

Coordinator's rulings on batch 17: doubt 1 is #868; `test_a_book_shared_to_read_is_never_changed_nor_one_to_write_taken_off` now has "(#868)" in a comment beside the words it pins. Batch 7's `x__from_last_year__mutmut_49` entry now says its `shape:` line goes once #842 item 3 lands. Note 40's xfail was already in batch 17.

Notes 25: `ui/taxpanels.py` is the same at 849031dd and MojoKata main (8cce9cdc), so nothing is stale. No function of the batch is an every-test one (notes 28, 38, 41), so all 35 went in the proof.

Files:
- `web/server/tests/test_taxpanels_savings.py`: direct tests of `_build` on rows written straight to the database (the file's way), through helper `_panels`. Added:
  - `test_the_panels_interest_total_is_its_payers_sum`.
  - `test_a_limit_met_exactly_is_not_passed_and_names_no_other_account`: a joint book. Ann put in exactly the 4,500 Roth IRA amount the MAGI allows her; Bob put in exactly his 7,500 IRA limit. Neither is over, and neither names an account it is held across.
  - `test_the_panels_carry_each_filers_8606_basis_and_a_conversions_taxed_part_or_its_wait`: Ann's basis carried from her 2025 return, so her conversion is taxed but for its share (750.00). Bob has none carried, so his waits, saying for what.
  - `test_the_panels_name_each_dependents_relation_and_age`: a son of 12, and a relative with no relation or birth year.
  - `test_the_panels_list_each_estimated_payment_by_where_quarter_and_amount`.
  - `test_the_giving_panel_sets_apart_what_isnt_deductible_and_counts_acknowledgements_missing`: a QCD apart; four gifts deductible, totalled; 2 acknowledgements missing (two unmarked of $250 or more, one marked, one under $250).
  - `test_the_panels_carry_a_529s_state_deduction`.
  - `test_the_panels_name_what_secures_a_loan_and_its_points_purpose`: a real `Loan` row with its purchase points and the home it names.
- `web/server/tests/test_taxpanels.py`, through the routes. Added:
  - `test_schedule_ds_boxes_total_each_column_of_their_rows`: boxes A (a washed loss) and D, each with its four totals.
  - `test_each_export_downloads_as_a_file_named_for_its_year`: the CSV, TXF and PDF, each with its content type and `attachment; filename=…`.
- `web/server/tests/test_taxbooks.py`: the #868 comment only.

No stubs: every figure comes from real rows.

Counts (35): killed 30, standing 0, queued 5, bug 0, still left 0.

Queued:

- `moolakata.ui.taxpanels.x__build__mutmut_174` (line 335) and `moolakata.ui.taxpanels.x__build__mutmut_285` (line 394), each a sum's `Decimal(0)` start dropped: equivalent: an empty sum's int 0 goes through `Money`'s validator (`money.parse`), which makes it `Decimal('0')`, the same as `Decimal(0)`. With any amount the sum is a Decimal either way.
- `moolakata.ui.taxpanels.x__download__mutmut_2` (line 457, a str body left unencoded): equivalent: Starlette's `Response.render` encodes a str with its charset, utf-8, as `.encode()` does. The content type's charset is set from the media type, whatever the body's type.
- `moolakata.ui.taxpanels.x__download__mutmut_11`, `_12` (line 461, the header's name in lower or upper case): equivalent: Starlette lowercases every header name (`init_headers`), and HTTP header names are case-insensitive.

Killed:
- `x__build__mutmut_145` to `_147` (box totals).
- `_176` (interest total), `_287` (deductible total).
- `_224`, `_229`, `_232` (a limit met exactly; no other account named).
- `_238` (basis carried), `x__movement__mutmut_5`, `_6` (taxed part, wait).
- `_248`, `_249` (relation, age).
- `_263` to `_268` (estimated payments).
- `_280`, `_281`, `_289` to `_291` (set apart, acknowledgements missing).
- `_296` (state deduction), `_326`, `_328` (secured by, points purpose).
- `x__download__mutmut_6`, `_9`, `_10` (the file's disposition).

Proof: `dongryphon/MoolaKata:48340809830`, killed 30, survived 5 (about 50 minutes). Every one counted killed shows killed; the 5 that survived are the 5 queued above.

Doubts:

- I tried each change first on a scratch copy (notes 1, 30 and 37; `lane-23-b18-trial`, deleted after). The unchanged copy passed and a broken copy failed first. Exactly the 30 counted killed were killed.
- The export file names (`form-8949-2026.csv`, `moolakata-2026.txf`, `tax-summary-2026.pdf`) are pinned as the code names them. S8.2 names the exports, not their files. A user sees the names when saving, so I read them as behaviour.
