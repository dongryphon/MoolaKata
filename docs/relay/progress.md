# Relay progress: settling mutation survivors, lane 26

Batches 24 to 33 of area store (docs/relay/batch-N.txt; the area's batches are numbered across lanes 24 to 26): `moolakata/store/repos/rules.py`, `moolakata/store/repos/secrets.py`, `moolakata/store/rows.py`, `moolakata/store/schema_check.py`, `moolakata/store/scoping.py`, `moolakata/store/tables/_base.py`, `moolakata/store/tables/shares.py`, `moolakata/store/types.py`, `moolakata/store/views.py`; whole functions of about 40 survivors, a function with more a batch of its own, 492 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 24

Files: `web/server/tests/test_rules.py` (3 tests: `test_a_users_rules_are_their_own_live_ones_by_position_then_age`, `test_a_rule_categorises_an_uncategorised_transaction_without_parts_in_its_account`, `test_a_rule_says_it_changed_a_transaction_only_when_it_did`, with helpers `_rows`, `_other_user`, `_both_row_orders`), `web/server/tests/test_store.py` (2 tests: `test_a_secret_is_its_record_types_its_records_and_its_fields_alone`, `test_a_record_by_its_keys_is_the_live_one_else_the_latest_deleted`). Real rows throughout, no stubs.

Counts: killed 30, standing 0, queued 4, bug 0, still left 0 (34).

Queued:
- `moolakata.store.repos.rules.xǁRulesǁ__init____mutmut_15`: equivalent: the `Category.id.in_(...)` narrows the categories read to those the rules name; `apply` only ever looks a rule's own category up in `_cats`, so with every live category read the answer is the same and only the read's size differs.
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_6`: equivalent: `rename` builds its matcher from the rule's payee text alone (no account, direction or size), so `matches` never reads the account passed (`""` or None).
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_15`: equivalent: the same matcher has no direction or size bounds, so the amount passed (0 or 1) is never read.
- `moolakata.store.repos.rules.xǁRulesǁrename__mutmut_16`: equivalent: the account passed is never read (as `_6`); also the tool's placeholder text "XXXX" (note 13b).

Proof: `dongryphon/MoolaKata:47451592001`: killed 30, survived 4 (the four queued).

Doubts:
1. `of_user`'s owner and deleted filters (`_9`, `_10`), `__init__`'s deleted-category filter (`_16`), `_split`'s and `_rule_tags`' filters are counted killed, not "standing: filter": `Rules` runs unscoped in the import (`repos/ledger.py`, `Rules(srv, ...)`) and in a receipt's reading, where no access view applies, so an unscoped test tells them apart (as lane 9 did for `Connector.deleted`).
2. `secrets.remove_5` and `_row_5` (the record type dropped) are killed with the same id under two record types, made by hand: ids carry their type's prefix, so no caller makes that shape. Counted killed under note 22 (a key part kept and tested directly), no `shape:` line queued; say if you want one.
3. `of_user`'s `createdAt` tiebreak and `by_key`'s deleted-at order are pinned under both SQLite row orders (`PRAGMA reverse_unordered_selects`, note 16a); the pragma is set back off in a `finally`.
