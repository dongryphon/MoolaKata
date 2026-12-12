# Relay progress: settling mutation survivors, lane 32

The H1.29 closing run's survivors and no-tests changes of areas core, ui, people and options (408 changes, 85 functions), from main dfe1654b; batches 1 to 9 (docs/relay/batch-N.txt), whole functions of about 40, a function with more a batch of its own. Proofs on dongryphon/MoolaKata.

## Batch 2

Files: `test_people_edges.py` (rows made by hand where the shape is one no save makes).

Counts (45): killed 17 (3 proven, 14 killed (local), proof pending: memory), standing 0,
queued 28, bug 0, still left 0.

Killed: `_bare` 5 (a relationship to John's private person, which Jane can't read, still
names the remote user's person: read as the server); `user_of` 5; `Graph.__init__` 38.

Proof pending: memory (killed (local), every-test): `people.x_make__mutmut_3`, `_4`, `_11`,
`_12`, `_13`, `_14`, `_15`, `_18`, `_26`, `_27`, `_28` (a person of neither sex refused, the
Problem's code and words and its field error pinned: a second guard behind the API's own
check, note 22); `people.x_spouse_users_ever__mutmut_9`, `_11`, `_12`.

Queued (28):
- `net.xǁ_Networkǁ__init____mutmut_3`, `_4`, `_5`, `_8`, `_9`, `_10`, `_13`, `_14`, `_15`: mark: the pool's sizes and keep-alive are tuning values (note 14), marked `# pragma: no mutate` inside the call's brackets, where mutmut ignores a mark; it needs `# pragma: no mutate start`/`end` around the statement.
- `net.xǁClientǁ__init____mutmut_36`: mark: the same, `timeout=TIMEOUT` marked inside `super().__init__(...)`'s brackets.
- `options.x_against_words__mutmut_6`, `_7`: shape: the contracts held the other way are never 0 nor fractional (`opened_against` lists only contracts held; contracts move whole, note 16f).
- `options.x_expire_due__mutmut_13`: equivalent: an account of no investing type holds no options; the type filter only narrows the read.
- `options.adjust.x_with_split__mutmut_27`: equivalent: contracts that can meet (one adjusted onto another) share an expiry, and the default sorting takes them by strike within one, so the same one moves first either way.
- `options.strategies.x_risk_of_account__mutmut_33`: equivalent: a spare count of 0 covers nothing (`if spare.get(held)`).
- `options.strategies.x_risk_of_account__mutmut_62`, `_63`, `_81`, `_113`, `_114`, `_124`: equivalent: the payoff (`figures`, `capital_at_risk`) reads neither a leg's instrument nor its symbol.
- `options.strategies.x_risk_of_account__mutmut_86`: equivalent: a quantity of 0 is passed over before (`if oc is None or not qty: continue`).
- `options.strategies.x_risk_of_account__mutmut_87`: shape: a fractional call held is no shape the trades make (contracts move whole, note 16f).
- `people.x__bare__mutmut_8`, `_9`: equivalent: `.first()` reads one row whatever the limit.
- `people.x__bare__mutmut_10`, `_11`: equivalent: unread text (the `unscoped=` reason, note 4).
- `people.x_ended_on__mutmut_7`: remove: `ended_on`'s `deaths` parameter is never passed (its one caller, `ui/people.py`, reads the deaths itself).

Proof: dongryphon/MoolaKata:48901811034: killed 3 (`_bare` 5, `user_of` 5, `Graph.__init__`
38), survived 19 (the queued, as expected). Every-test names left out (14).

Doubts: none.

## Batch 1

Files: `test_alerts.py` (two tests' data changed: an alert resolved meanwhile and opened last,
read first; the summary's passed-over users renamed to sit between two sent in name order),
`test_server_wiring.py`, `test_category_merge.py`, `test_certs.py`, `test_figures.py`,
`test_mail.py` (the folder's listing order stood in for: a `Path` subclass whose `glob` lists
the unreadable entry first), `test_mcp.py`, `test_middleware.py`, `test_net.py`.

Counts (40): killed 21 (17 proven, 4 killed (local), proof pending: memory), standing 0,
queued 19, bug 0, still left 0.

Killed: `evaluate` 70; `daily_summaries` 54, 77; `Server.import_cap` 16, 17; `plan` 49;
`own_key_read` 25; `combine` 63; `empty_periods` 7, 8; `expire_written` 31; `_answer` 9, 12
(NaN/infinity refused), 17, 20, 21 (content type); `system_resolver` 8.

Proof pending: memory (killed (local), every-test, left out of the proof names):
`xǁSecurityHeadersǁ__call____mutmut_34`, `xǁBodyLimitǁ__call____mutmut_144`,
`xǁSessionCookieǁ__call____mutmut_42`, `xǁSessionCookieǁ__call____mutmut_44`.

Queued (19):
- `categories.x_loan_parts__mutmut_11`: equivalent: the lookup reads only the budget parts' keys; the `builtIn` filter only narrows the read.
- `events.xǁBrokerǁ__init____mutmut_4`: equivalent: `stopping` is read only as `not broker.stopping`; None and False read alike.
- `exactjson.x_unmark_bytes__mutmut_2`: equivalent: the `\u0000` test is a shortcut; the pattern matches nothing in bytes without it.
- `ids.x_decode__mutmut_6`: equivalent: differs only for an id starting "X", the tool's placeholder text (note 13b); "X" is no id letter, refused by the loop after.
- `listener.x_self_signed__mutmut_82`: equivalent: BasicConstraints' critical flag on a leaf, which RFC 5280 leaves open (note 18).
- `listener.x_run__mutmut_13`: mark: the 1-second allowance for a repeated signal is a tuning value no requirement names (already `# pragma: no mutate` on its constant); its bound is no rule (note 14).
- `mcp.x__answer__mutmut_4`, `_5`: equivalent: None reads as False for `ensure_ascii` and `allow_nan`.
- `mcp.x__answer__mutmut_6`, `_10`: equivalent: JSON whitespace (default separators); every reader parses the same value.
- `mcp.x__answer__mutmut_8`, `_11`: equivalent: `ensure_ascii` true writes `é` for `é`; every JSON reader reads the same text.
- `mcp.x__answer__mutmut_22`: equivalent: a media type is read in any case (RFC 9110 §8.3.1); the test reads it lowered (note 18).
- `middleware.xǁAddressRangesǁ__call____mutmut_36`: equivalent: "XXXX" (placeholder, note 13b) is no address either; both fail the range check.
- `middleware.xǁBodyLimitǁ__init____mutmut_7`: equivalent: a stand-in session lookup answering 0 or None is no user either way (`if user`).
- `middleware.xǁBodyLimitǁ__call____mutmut_101`: equivalent: placeholder (note 13b); `who` is read only for uploads and bodies past 64 KB, never with this value.
- `net.x_system_resolver__mutmut_4`, `net.xǁGuardǁcheck__mutmut_26`: remove: the resolver's port changes no address `getaddrinfo` answers for a TCP connection; drop the `port` parameter from `Resolver`.
- `net.xǁ_Decodedǁ__iter____mutmut_29`: equivalent: the raw-deflate retry runs only on the first piece (`first`), when `size` is 0, so `max - size` and `max + size` agree.

Proof: dongryphon/MoolaKata:48907719949 (one run for batches 1, 3, 4, 5 and 6, 251 names: killed 192, survived 59, nothing else); this batch's 30 names: killed 17, survived 13 (the queued). Every-test names left out.

Doubts:
- Two existing tests' data changed rather than new tests added (`test_alerts.py`: an alert opened last, resolved meanwhile; the daily summary's passed-over users renamed so each sits between two sent in name order, as the users are now read by a declared sorting).
- A first proof run, dongryphon/MoolaKata:48901161130, was cancelled when batch 2's run was dispatched on the same branch (the workflow's per-ref concurrency); its names were proven in the run above.

## Batch 3

Files: `test_people_edges.py`, `test_ratelimit_window.py`, `test_sandbox.py` (the prctl test
calls the real kernel with two calls that change nothing: clearing the ambient capabilities a
test process holds none of, and a seccomp program of no instructions, refused for its length
before anything is installed; `not_dumpable`'s test stands in for the C library and
`resource.setrlimit`, the OS boundary, so the test's process keeps its core dumps and stays
dumpable).

Counts (48): killed 27 (26 proven, 1 killed (local), proof pending: memory), standing 0,
queued 21, bug 0, still left 0.

Killed: `Graph._joined` 8; `Window.clear` 1, 2, 3; `_prctl` 3, 6, 14, 15, 17, 20;
`not_dumpable` 1–13, 15, 16, 17 (16). The no-tests ones now have tests in the tests' process.

Proof pending: memory (killed (local), every-test): `ratelimit.xǁWindowǁ_sweep__mutmut_1`
(lapsed keys swept once a window, not at every hit: a clock started at 1000, as a monotonic one
is, tells them apart).

Queued (21), and beside a kill:
- `ratelimit.xǁWindowǁclear__mutmut_1`, `_2`, `_3` (killed): remove: `Window.clear` is called nowhere in `src/`.
- `people.tree.xǁGraphǁrelations__mutmut_303`, `_305`: equivalent: only entered relations (all rank 99) take the default place, so it never meets another place in a comparison.
- `ratelimit.x_address_key__mutmut_4`: equivalent: "" and "XXXX" (placeholder, note 13b) are both no address; each falls back to the host as given.
- `reimbursements.x_marked__mutmut_35`, `_37`: equivalent: SQLAlchemy infers the join from the one foreign key between `Split` and `Transaction`: the same condition.
- `reimbursements.x_marked__mutmut_56`: equivalent: the payments are looked up only for these marks; the filter only narrows the read.
- `reimbursements.x_offers__mutmut_21`, `_28`: equivalent: a deposit of 0 or less leaves nothing free (`f > 0` drops it after).
- `reimbursements.x_offers__mutmut_61`: equivalent: deposits equal to what is awaited already sort first by the first key; the second key only differs among them, alike for all.
- `sandbox.x__prctl__mutmut_1`: remove: `_prctl`'s `arg` default is used by no caller in `src/` (each passes its argument).
- `sandbox.x_not_dumpable__mutmut_14`: equivalent: `_prctl(PR_SET_DUMPABLE, )` passes `arg`'s default, 0.
- `sandbox.x__filter__mutmut_34`, `_35`, `_46`, `_47`, `_57`, `_58`, `_78`, `_79`, `_144`, `_145`: equivalent: a jump offset on a non-jump BPF instruction (a load or a return), which the kernel ignores (note 18).

Proof: dongryphon/MoolaKata:48907719949 (one run for batches 1, 3, 4, 5 and 6, 251 names: killed 192, survived 59, nothing else); this batch's 46 names: killed 26, survived 20 (the queued). Every-test names left out.

Doubts:
- The `_prctl` test reaches the real kernel in the test's process (Linux only, as the module is): clearing ambient capabilities and a seccomp program of no instructions, which changes nothing; a CI off Linux would need it skipped.

## Batch 4

Files: `test_sandbox.py` (the C library stood in for, so the test's own process installs no
filter; each prctl recorded as the kernel would get it, the seccomp program read through its
pointer during the call; `platform.machine` stood in for to pick each machine).

Counts (45): killed 41, standing 0, queued 4, bug 0, still left 0. These were no-tests: they
now have tests in the tests' process.

Killed: `no_network` 1–16, 21–45.

Queued (4):
- `sandbox.x_no_network__mutmut_17`, `_18`, `_19`, `_20`: equivalent: a ctypes Structure's field names are Python's alone; the layout the kernel reads (an unsigned short, then a pointer) is the same.

Proof: dongryphon/MoolaKata:48907719949 (one run for batches 1, 3, 4, 5 and 6, 251 names: killed 192, survived 59, nothing else); this batch's 45 names: killed 41, survived 4 (the queued). Every-test names left out.

Doubts: none.

## Batch 5

Files: `test_sandbox.py` (Landlock's calls stood in for through the C library, so the test's
process gives up nothing: the ruleset a real descriptor of /dev/null, each rule read as the
kernel reads it, its descriptor named by its path from /proc/self/fd).

Counts (93): killed 88, standing 0, queued 5, bug 0, still left 0. These were no-tests: they
now have tests in the tests' process.

Killed: `read_only` 1–9, 11–23, 26–58, 61–93.

Queued (5):
- `sandbox.x_read_only__mutmut_10`: equivalent: `struct.pack("q", FS_ALL_V1)` and `"Q"` write the same bytes for a value below 2**63.
- `sandbox.x_read_only__mutmut_59`, `_60`: equivalent: `"=qi"` and `"=QI"` write the same bytes for rights below 2**63 and a descriptor of 0 or more.
- `sandbox.x_read_only__mutmut_24`, `_25`: equivalent: differ only for a ruleset numbered 0, which the worker never gets: its standard input is its pipe (`receipts/reading.py`, `stdin=PIPE`), so descriptor 0 is always taken.

Proof: dongryphon/MoolaKata:48907719949 (one run for batches 1, 3, 4, 5 and 6, 251 names: killed 192, survived 59, nothing else); this batch's 93 names: killed 88, survived 5 (the queued). Every-test names left out.

Doubts: none.

## Batch 6

Files: `test_tags_records.py`, `test_activity_text.py`, `test_conventions.py` (`_rate_in`'s
check built in the test as well, since `Rate` and `ResetRate` are built at import, where no
change runs; `IdOf` built in the test, as the existing schema test does).

Counts (42): killed 21 (20 proven, 1 killed (local), proof pending: memory), standing 0,
queued 21, bug 0, still left 0.

Killed: `_changes` 11, 12; `_rate_in` 1–9 (no tests before); `IdOf` 1–6, 17; and
`ui.categories._names` 2, 3, which I had queued as unread text (note 4): the proof shows a
test reaches that reason (not one of this lane's), so they count killed.

Proof pending: memory (killed (local), every-test): `tags.x_of__mutmut_19` (a deleted tag on
no item, its link left live by hand: a second guard, note 22).

Queued (21):
- `settings.x_section__mutmut_18`: equivalent: the answer is built for the section's keys alone; the key filter only narrows the read.
- `sharing.x_portfolio_accounts__mutmut_14`, `_16`: equivalent: the join inferred from the one foreign key is the same condition.
- `static.x_router__mutmut_2`: equivalent: `include_in_schema=None` reads as False.
- `tags.x_owned__mutmut_13`: equivalent: only the named tags are read out of `found`; the id filter only narrows the read.
- `tags.x_of__mutmut_21`, `_23`, `tags.x_set_on__mutmut_15`, `_17`: equivalent: the join inferred from the one foreign key is the same condition.
- `tags.x_set_on__mutmut_19`: equivalent: `select(entity, None)` reads a null column the loop drops (`for row, _`).
- `tasks.xǁTasksǁ_launch__mutmut_3`: equivalent: `requested` is read only by `task.requested or ...`; None and False read alike.
- `ui.activity.x_render__mutmut_17`, `_19`, `_69`, `_77`: equivalent: "XXXX" (placeholder, note 13b) names no record, as "" names none.
- `ui.activity.x_render__mutmut_63`, `_65`, `_71`, `_73`: remove: every writer of a share entry records `granteeKind` and `granteeId` (`ui/sharing.py`, `dev/seed_sharing.py`), so the defaults are never read (the docstring says none needs one).
- `ui.activity.x__filtered__mutmut_13`: equivalent: ids carry their table's prefix, so only a gift plan's entries name a plan's id.
- `ui.conventions.xǁExactRouteǁget_route_handler__mutmut_15`: equivalent: "XXXX" (placeholder, note 13b), like "", holds no "json".

Proof: dongryphon/MoolaKata:48907719949 (one run for batches 1, 3, 4, 5 and 6, 251 names: killed 192, survived 59, nothing else); this batch's 37 names: killed 20, survived 17 (the queued). Every-test names left out.

Doubts: none.

## Batch 7

Files: `test_positions_rules.py`, `test_portfolios.py`, `test_save.py`, and a new
`test_save_may.py` (`test_save.py`'s autouse fixture swaps the save's kinds for two of its own,
so a test through the app's tax book kinds needs a file of its own). One test changes a
closed trade's kind by hand (a buy to open while short, as no save makes it).

Counts (44): killed 33 (30 proven, 3 killed (local), proof pending: memory), standing 0,
queued 9, bug 0, still left 2.

Killed: `held_one_way` 16 (a conflict already there, made by hand, refuses no other trade), 58;
`kept_one_way` 32; `moved` 73 (each check of a save of several, keyed per record, runs: not
only the first); `_adjusted_long` 1, 3, 5, 7, 8, 10–17, 19–26, 30, 32 (one put through every
kind of step, long at its adjustment, one short; more opened after on each adjusted contract,
then all closed: the side counts); `_account_trades` 9 (two trades of one save, alike in day
and time, taken by id: the test gives them ids in order), 87; `_return_row` 17.

Proof pending: memory (killed (local), every-test): `ui.save.x__new_id__mutmut_20` (an id a day
off exactly is taken), `ui.save.x__may__mutmut_79`, `_85` (a record made under a tax book only
read is refused naming "this tax book").

Queued (9):
- `ui.options.x_held_one_way__mutmut_17`: equivalent: `was` is read only when `now` has something; with none, `made` is empty either way.
- `ui.options.x_held_one_way__mutmut_37`: equivalent: a contract `opened_against` lists is held, never 0.
- `ui.options.x_held_one_way__mutmut_38`: shape: a fractional count held the other way (contracts move whole, note 16f).
- `ui.options.x_kept_one_way__mutmut_1`: equivalent: deleting a row that is no option trade (a stock or cash row) changes no contract's side; the check then finds nothing.
- `ui.options.x_moved__mutmut_1`: equivalent: the only rows naming a contract other than moves are option trades, which never reach `moved` (made by `make_trade`; an update of one is refused "option-kind").
- `ui.positions.x__adjusted_long__mutmut_31`: equivalent: an adjusted contract is held when it is adjusted, never 0.
- `ui.save.x_apply__mutmut_24`, `_25`: equivalent: SQLite reads a PRAGMA in any case.
- `ui.save.x_apply__mutmut_89`: equivalent: the entity is read only for a stale (412), which no check run after the ops raises.

Still left (2):
- `ui.positions.x__account_trades__mutmut_15`, `_16`: the adjustment-last key only changes the order for a trade typed after an adjustment on its day; tried with an open of the old contract (taken; a close is refused, nothing held at the day's end) and of the new one: the trade rows came out the same. No case found that tells it apart; it may be equivalent.

Doubts:
- `_account_trades` takes rows alike in day and time (one save, one instant) by id, and the browser's ids within one millisecond are random (`made_at`): a save of a buy to open and its sell to close on the same day showed the trade long 2 and still open in a first try, by the ids drawn. The test gives ids in order to pin the rule as written; whether the lots and this listing should take a save's rows in op order is the owner's (no issue filed).

Proof: dongryphon/MoolaKata:48911843466 (one run for batches 7, 8 and 9, 87 names: killed 64, survived 16, not run 7); this batch's 38 names: killed 30, survived 7 (the queued and still left), not run 1
(`ui.options.x_moved__mutmut_1`, queued). Every-test names left out.

## Batch 8

Files: `test_settings_routes.py`, `test_sharing.py` (the Share dialog also read through
`ui.sharing.view` in an unscoped session, where the owner's access views don't already leave
out removed rows: the dialog's own filters are second guards, note 22, tested with rows
removed by hand), `test_washes_recompute.py` (with batch 9's chain test, in this commit).

Counts (41): killed 30 (29 proven, 1 killed (local), proof pending: memory), standing 0,
queued 9, bug 0, still left 2.

Killed: `_setting_apply` 55, 56, 57 (no tests before: a password saved as none removes it);
`_settings_after` 74, 90, 91, 92, 104, 105, 106 (a password kept with no username stays; one
saved with the username cleared stays; the username cleared takes the password, its Activity
entry naming both, note 43); `_sign_in_needs_password` 12, 13, 14, 35, 39, 45, 48, 49, 50 (the
refusal at the password names its own record when another setting comes first);
`_copies_choices` 23, 31, 32, 33; `view` 44, 77; `_linked` 10, 31; `_round` 45; and
`_recompute` 113 (`raw=False`), which I had as still left: the proof shows a test catching it
(none of mine, which passed under it locally).

Proof pending: memory (killed (local), every-test): `washes.x_household__mutmut_8` (a household
runs through a former husband to his wife since).

Queued (9):
- `ui.sharing.x_view__mutmut_184`, `_185`: remove: `sharing.name_of` reads neither `s` nor `kind` (it answers `obj.name`).
- `ui.sharing.x__share_update__mutmut_2`, `x__share_read__mutmut_11`: remove: `_share_current` never reads `ctx`.
- `user_zones.x__redate__mutmut_18`, `_20`: equivalent: the join inferred from the one foreign key is the same condition.
- `user_zones.x__redate__mutmut_29`: equivalent: SQLite's LIKE matches ASCII letters in any case, so "BTC:%" matches what "btc:%" does.
- `valuation.x_prices__mutmut_36`: remove: `_tiers` answers every id it is asked for, so `iid in found` is never false.
- `washes.x__recompute__mutmut_68`: equivalent: buys are looked up only by the instrument of a loss, which is of the classes; the class filter only narrows the read.

Still left (2):
- `washes.x__recompute__mutmut_109`, `_112` (`raw=None`, `raw` left out, both false): no test of mine tells them apart, and the proof didn't run them (`not run`: its job, core.n-2, took an hour on the washes changes, which nearly every test reaches). `_recompute` deletes the household's own wash sales before it loads, `led.washes` is set from this round's rows after, and `_carried_in` reads a source outside the household with its own wash sales either way; a difference would need a ledger the same session loaded not raw before the delete. Since `_113` (`raw=False`, the same in effect) was caught in the proof, these two likely are too once run: worth a run alone (per_job=1).

Proof: dongryphon/MoolaKata:48911843466 (one run for batches 7, 8 and 9, 87 names: killed 64, survived 16, not run 7); this batch's 39 names: killed 29, survived 7 (the queued), not run 3
(`_recompute` 68, queued; 109 and 112, still left). Every-test names left out
(`washes.x_household__mutmut_8`, `valuation.x_prices__mutmut_36`).

Doubts: the washes changes run nearly the whole suite each (core.n-2 took an hour for 14
changes and left 7 unrun); `washes._recompute`, `_carry` may want per_job=1 like the
every-test functions.

## Batch 9

Files: `test_webaddress.py` (new: no test file named the module); `test_washes_recompute.py`'s
chain test came in batch 8's commit (A to Z to M, the accounts worked out by name, M before Z,
so M's shares are carried from Z only once Z's are carried from A, in a second pass).

Counts (10): killed 5, standing 0, queued 5, bug 0, still left 0.

Killed: `_carry` 15, 27, 28, 29; `why_not` 10.

Queued (5):
- `washes.x__carry__mutmut_7`: equivalent: `changed` is read only as `not changed`; None and False read alike.
- `washes.x__carry__mutmut_8`: equivalent: starting `changed` true only skips the early return; the passes after change nothing.
- `washes.x__carry__mutmut_11`: equivalent: every transfer in whose transfer out is in these ledgers is in `carried_in` (`_carried_in` pairs each in with its out of the same instrument in another account).
- `washes.x__carry__mutmut_16`: equivalent: `id(None) not in moved` is always true, so every source is replayed again (the cache is never hit, `moved` still keyed by `id(src)`), with the same result.
- `washes.x__carry__mutmut_23`: shape: a transfer out its source's replay moved no lots for (`lots` None) — a transfer out of shares the account doesn't hold.


Proof: dongryphon/MoolaKata:48911843466 (one run for batches 7, 8 and 9, 87 names: killed 64, survived 16, not run 7); this batch's 10 names: killed 5, survived 2 (`_carry` 16, 23), not run 3 (`_carry` 7,
8, 11; all queued).

Doubts: batch 9's commit message names the chain test, which landed in batch 8's commit.
