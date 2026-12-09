# Relay progress: settling mutation survivors, lane 24

Batches 1 to 11 of area store (docs/relay/batch-N.txt; the area's batches are numbered across lanes 24 to 26): `moolakata/store/access_views.py`; whole functions of about 40 survivors, a function with more a batch of its own, 360 survivors in all, from the H1.29 rest round's final records (committed at 5f75d441 on h1-29-rest). Branched from main 242f5840, where these modules' code is the same. Lanes 14 to 27 run side by side, each writing tests only to its own files (brief, *Test files*). One agent at a time; the coordinator checks each batch before the next starts. Proofs on EpiphanySoft/MoolaKata.

## Batch 1

Files: `web/server/tests/test_leaks.py` (seven tests, on the module's `household` world; no stubs).

Counts (38): killed 18 (6 proven, 12 killed (local), proof pending: memory), standing 0, queued 20, bug 0, still left 0.

Killed (18): `access_table` 20, 22, 23, 26, 32, 34 (the selectable's key, text keys and boolean
permissions read back as True/False); `has_view` 9, 10 (john's session reads only the account
share that reaches him), 14 (admin data: admins read it all, john none); `_cols` 12, 15, 16 (a
miscount refused); `_per_user` 9, 10 (a per-user row is (1,1,0,0,1); one declared configurable
gives `configurable`); `_access_user` 3, 5, 6 and `_access_member` 3 (the base views' column
names, by `PRAGMA table_info`: a raw read by name sees the alias's case).

Also queued beside a kill (notes 3), not counted again:
- `x_access_table__mutmut_20/22/23/26/32/34`: shape: no caller reads the selectable's key or column types: `access.perms`, `listing` and `holders_of` wrap each permission in `bool()`, `scoping._held` tests truthiness; the declared key and Boolean are what they could rely on instead.
- `x__cols__mutmut_12/15/16`: shape: every caller passes all seven values; `strict` refuses a miscount only a code change could make (a short view would also fail `schema_check`'s seven-columns check).
- `x__per_user__mutmut_9`: shape: no table is declared per-user and configurable (`Connection`, the one schema.md §7.1 names, is written by hand through `_per_user_body`), so `Seen.per_user(configurable=)` and `_per_user`'s `cfg` branch are never True; `_per_user` and `_per_user_body` repeat each other.

Queued (20):
- `x__root__mutmut_3`: remove: `_root_body`'s `share` is never read (a root's grants come from its `<Table>Share`, named from the table in `_grants`), so `_root`'s and `_tax_book`'s share arguments go nowhere.
- `x__grants__mutmut_11`: equivalent: SQL reads its words and names in any case (lowercased join and filter; no output name changes).
- `x__grants__mutmut_14`: equivalent: SQL reads its words in any case (`union all`).
- `x__grants__mutmut_16`: equivalent: SQL reads its words and names in any case.
- `x__grants__mutmut_17`: equivalent: SQL reads its words and names in any case (alias `M`, columns uppercased; no AS name changes).
- `x__child__mutmut_7`: equivalent: SQL reads names in any case (alias `C`).
- `x__child__mutmut_14`: equivalent: SQL reads names in any case (`C.ID`; its AS "targetId" stays).
- `x__child__mutmut_17`: equivalent: SQL reads names in any case (`P."USERID"`; its AS "userId" stays).
- `x__per_user__mutmut_7`: equivalent: SQL reads names in any case (alias `T`).
- `x__per_user__mutmut_28`: equivalent: SQL reads names in any case (`T.ID`; its AS stays).
- `x__admin__mutmut_26`: equivalent: SQL reads names in any case (`A."USERID"`; its AS stays).
- `x__access_user__mutmut_8`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_user__mutmut_9`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_member__mutmut_5`: equivalent: SQL reads its words and names in any case (the FROM).
- `x__access_member__mutmut_6`: equivalent: SQL reads its words and names in any case (the FROM, alias `M`).
- `x__access_member__mutmut_8`: equivalent: SQL reads its words and names in any case (the group join).
- `x__access_member__mutmut_9`: equivalent: SQL reads its words and names in any case (the group join).
- `x__access_member__mutmut_11`: equivalent: SQL reads its words in any case (`and g.active`).
- `x__access_member__mutmut_17`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__access_admin__mutmut_2`: equivalent: SQL reads its words and names in any case, and a bare column's view name is its source's (`userId` from AccessMember, checked with `PRAGMA table_info`), so even the view's column keeps its name.

The equivalents could take `# pragma: no mutate` as `_activity`'s case-only lines did; that's a mark, so queued.

Proof: `EpiphanySoft/MoolaKata:47451823501`: killed 6, not run 32. Its one mutate job (store.n-1, job 145471942648) stopped on memory ("12.0 GB past the 12 GB limit") at `has_view`'s first change, which every test reaches (every scoped query asks it); the six `access_table` changes before it show killed, everything after it not run. Per notes 23, not re-run.

Proof pending: memory (12, each killed in a scratch-copy trial of every batch change against the new tests, which also showed the 20 queued ones surviving):
`x_has_view__mutmut_9`, `x_has_view__mutmut_10`, `x_has_view__mutmut_14`, `x__cols__mutmut_12`, `x__cols__mutmut_15`, `x__cols__mutmut_16`, `x__per_user__mutmut_9`, `x__per_user__mutmut_10`, `x__access_user__mutmut_3`, `x__access_user__mutmut_5`, `x__access_user__mutmut_6`, `x__access_member__mutmut_3`. Only the three `has_view` ones reach every test; the other nine were left unrun by the stop and would prove in an ordinary run without them.

Doubts for the coordinator:
1. The base views' column-name test (`test_the_base_views_name_their_columns_as_every_rule_reads_them`) kills changes that only change case of an AS name. No reader in src reads those views raw by name (every view matches in any case); I counted them killed because the view's columns are its schema (as `schema_check` pins the `<Table>Access` views' seven), and a raw read by name would see the other case. If you'd rather they were `equivalent:`, drop that test and move the four.
2. `test_a_per_user_view_declared_configurable_gives_its_user_configurable` calls private `_per_user` directly (notes 2, 3) and runs its SELECT on the household's Tag table.

## Batch 2

Files: none (no test added: every change in `_tax_book`, `_root_body` and `_person` is a case-only change to SQL text or an argument nothing reads).

Counts (40): killed 0, standing 0, queued 40, bug 0, still left 0.

Queued (40):
- `x__tax_book__mutmut_3`: remove: `_root_body`'s `share` is never read (as batch 1's `x__root__mutmut_3`), so `_tax_book`'s `"tax-book"` goes nowhere.
- `x__tax_book__mutmut_10`: remove: the same unread `share` argument (`"TAX-BOOK"`).
- `x__tax_book__mutmut_7`: equivalent: SQL reads names in any case (`"taxbookEffective"`, `"taxbookShareEffective"` name the same views; the dependency pattern only looks for `…Access`/`…Target` and the base views).
- `x__tax_book__mutmut_37`: equivalent: SQL reads its words and names in any case (the filers' FROM).
- `x__tax_book__mutmut_38`: equivalent: SQL reads its words and names in any case (alias `B`).
- `x__tax_book__mutmut_40`: equivalent: SQL reads its words and names in any case (the filers' join).
- `x__tax_book__mutmut_43`: equivalent: SQL reads its words and names in any case (`acceptedat is not null`).
- `x__tax_book__mutmut_49`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__root_body__mutmut_19`: equivalent: SQL reads names in any case (`t."ownerid"`; its AS "userId" stays).
- `x__root_body__mutmut_28`: equivalent: SQL reads its words and names in any case (the owner's join; `"AccessUser"` is still named in `_grants`, so the view order keeps its edge).
- `x__root_body__mutmut_29`: equivalent: SQL reads its words and names in any case (the owner's join, uppercased; edge kept as above).
- `x__root_body__mutmut_31`: equivalent: SQL reads its words and names in any case (the owner's WHERE).
- `x__root_body__mutmut_32`: equivalent: SQL reads names in any case (`T."EFFECTIVEDELETED"`).
- `x__root_body__mutmut_44`: equivalent: SQL reads names in any case (`g."userid"`; its AS stays).
- `x__root_body__mutmut_45`: equivalent: SQL reads names in any case (`G."USERID"`; its AS stays).
- `x__root_body__mutmut_50`: equivalent: SQL reads its words and names in any case (the grants' WHERE).
- `x__person__mutmut_4`: equivalent: SQL reads names in any case (`U."PERSONID" = P.ID` in `own`).
- `x__person__mutmut_6`: equivalent: SQL reads its words and names in any case (`own`'s owner clause).
- `x__person__mutmut_10`: equivalent: SQL reads names in any case (`own`'s `"USEREFFECTIVE" AS X`).
- `x__person__mutmut_30`: equivalent: SQL reads names in any case (`P.ID`; its AS "targetId" stays).
- `x__person__mutmut_39`: equivalent: SQL reads its words and names in any case (the holders' FROM).
- `x__person__mutmut_40`: equivalent: SQL reads names in any case (the holders' FROM, alias `P`).
- `x__person__mutmut_43`: equivalent: SQL reads names in any case (`"ACCESSADMIN"`); `ordered`'s case-sensitive pattern loses PersonAccess's AccessAdmin edge, but the order it gives is unchanged (AccessAdmin 13th, PersonAccess 16th, checked) and SQLite makes a view before what it reads exists anyway.
- `x__person__mutmut_46`: equivalent: SQL reads names in any case (the holders' WHERE).
- `x__person__mutmut_66`: equivalent: SQL reads names in any case (`U."USERID"`; its AS stays).
- `x__person__mutmut_74`: equivalent: SQL reads names in any case (the public part's FROM and join; `"AccessUser"` is still named in the holders, so the order keeps its edge).
- `x__person__mutmut_105`: equivalent: SQL reads names in any case (the shared part's FROM).
- `x__person__mutmut_108`: equivalent: SQL reads names in any case (`_grants("person")` names `"personShareEffective"`).
- `x__person__mutmut_111`: equivalent: SQL reads its words and names in any case (the shared part's WHERE).
- `x__person__mutmut_131`: equivalent: SQL reads names in any case (`s."userid"`; its AS stays).
- `x__person__mutmut_132`: equivalent: SQL reads names in any case (`S."USERID"`; its AS stays).
- `x__person__mutmut_139`: equivalent: SQL reads its words and names in any case (the plans part's FROM).
- `x__person__mutmut_140`: equivalent: SQL reads names in any case (the plans part's FROM, alias `P`).
- `x__person__mutmut_142`: equivalent: SQL reads its words and names in any case (the gift plan join).
- `x__person__mutmut_143`: equivalent: SQL reads names in any case (the gift plan join, uppercased).
- `x__person__mutmut_146`: equivalent: SQL reads names in any case (`_grants("giftplan")`).
- `x__person__mutmut_147`: equivalent: SQL reads names in any case (`_grants("GIFTPLAN")`).
- `x__person__mutmut_149`: equivalent: SQL reads its words and names in any case (the plans part's WHERE).
- `x__person__mutmut_150`: equivalent: SQL reads names in any case (`P."EFFECTIVEDELETED"`).
- `x__person__mutmut_154`: equivalent: SQL reads its words in any case (`union all`).

As in batch 1, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. Every one of these runs whenever the views are made, so every test reaches them (note 28); none is counted killed, so none is in the proof.

Proof: nothing of batch 2 is counted killed, so it needs none (notes 20). Per notes 28, the proof carried batch 1's nine killed-local changes that its memory stop left unrun (`x__cols__mutmut_12/15/16`, `x__per_user__mutmut_9/10`, `x__access_user__mutmut_3/5/6`, `x__access_member__mutmut_3`), names in a scratch file, `docs/relay/batch-2.names` unchanged: `EpiphanySoft/MoolaKata:47461851362`: killed 2 (`x__per_user__mutmut_9`, `x__per_user__mutmut_10`), not run 7. Its one mutate job (store.n-1, job 145501080610) stopped on memory again ("12.0 GB past the 12 GB limit", after 41 minutes): `_cols`, `_access_user` and `_access_member` run whenever the views are made, so every test reaches them as it reaches `has_view`; they weren't left unrun only by the earlier stop.

Proof pending: memory (batch 1's, 10 now, each killed in batch 1's scratch-copy trial): `x_has_view__mutmut_9`, `x_has_view__mutmut_10`, `x_has_view__mutmut_14`, and the seven this proof left unrun: `x__cols__mutmut_12`, `x__cols__mutmut_15`, `x__cols__mutmut_16`, `x__access_user__mutmut_3`, `x__access_user__mutmut_5`, `x__access_user__mutmut_6`, `x__access_member__mutmut_3`. Batch 1's `_per_user` 9 and 10 are now proven (batch 1: 8 proven, 10 pending). Nothing new from batch 2.

Doubts for the coordinator:
1. Every function of this file that builds view SQL runs whenever a test makes a database, so its changes all reach every test: a proof of any of them that the job doesn't stop on is unlikely, whichever batch it's in (`_per_user` fit only because it is called for few tables). Later batches here will mostly be queued, but whatever they kill will likely land under "proof pending: memory" too; say if you'd rather they be proven another way (fewer workers, or a single-change job).
2. `x__person__mutmut_43` changes `ordered`'s graph (its pattern is case-sensitive) without changing the order; I counted it equivalent. `ordered`'s own order isn't needed by SQLite at all (a view may be made before what it reads), which may matter when `ordered`'s survivors come up.

## Batch 3

Files: none (no test added: every change in `_gift_plan` and `_gift` is a case-only change to SQL text, or the unread `share` argument).

Counts (29): killed 0, standing 0, queued 29, bug 0, still left 0.

Queued (29):
- `x__gift_plan__mutmut_8`: remove: `_root_body`'s `share` is never read (as batch 1's `x__root__mutmut_3`), so `_gift_plan`'s `"gift-plan"` goes nowhere.
- `x__gift_plan__mutmut_4`: equivalent: SQL reads its words in any case (`select a.* from (`).
- `x__gift_plan__mutmut_13`: equivalent: SQL reads names in any case (`_root_body("GIFTPLAN", …)` names `"GIFTPLANEffective"` and `_grants`' `"GIFTPLANShareEffective"`, the same views; neither matches `ordered`'s pattern, and `"AccessUser"`/`"AccessMember"` stay).
- `x__gift_plan__mutmut_20`: equivalent: SQL reads its words and names in any case (the person join).
- `x__gift_plan__mutmut_21`: equivalent: SQL reads its words and names in any case (the person join, uppercased).
- `x__gift_plan__mutmut_26`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__gift_plan__mutmut_30`: equivalent: SQL reads names in any case (`U.LOCAL`).
- `x__gift_plan__mutmut_32`: equivalent: SQL reads its words and names in any case (the linked-server EXISTS; `"AccessUser"` is still named in the outer join and the body, so the view order keeps its edge).
- `x__gift_plan__mutmut_35`: equivalent: SQL reads its words and names in any case (`and x."personid" = g."personid"`).
- `x__gift_plan__mutmut_36`: equivalent: SQL reads names in any case (`X."PERSONID" = G."PERSONID"`).
- `x__gift__mutmut_17`: equivalent: SQL reads names in any case (`G.ID`; its AS "targetId" stays).
- `x__gift__mutmut_20`: equivalent: SQL reads names in any case (`G."OWNERID"`; its AS "userId" stays).
- `x__gift__mutmut_27`: equivalent: SQL reads its words and names in any case (the owner part's FROM).
- `x__gift__mutmut_28`: equivalent: SQL reads names in any case (the owner part's FROM, alias `G`).
- `x__gift__mutmut_31`: equivalent: SQL reads names in any case (the owner's join; `"AccessUser"` is still named in the others part, so the order keeps its edge).
- `x__gift__mutmut_37`: equivalent: SQL reads names in any case (`_for_recipient("G", "u")` in the owner part).
- `x__gift__mutmut_39`: equivalent: SQL reads names in any case (`_for_recipient("g", "U")` in the owner part).
- `x__gift__mutmut_45`: equivalent: SQL reads its words and names in any case (`whole`'s count subquery).
- `x__gift__mutmut_46`: equivalent: SQL reads its words and names in any case (`whole`'s count subquery and `MIN(A.WRITABLE)`).
- `x__gift__mutmut_73`: equivalent: SQL reads its words and names in any case (the others part's FROM).
- `x__gift__mutmut_74`: equivalent: SQL reads names in any case (the others part's FROM, alias `G`).
- `x__gift__mutmut_77`: equivalent: SQL reads names in any case (the gift persons join).
- `x__gift__mutmut_79`: equivalent: SQL reads its words and names in any case (the gift plan join).
- `x__gift__mutmut_83`: equivalent: SQL reads names in any case (the gift plan join's second line).
- `x__gift__mutmut_85`: equivalent: SQL reads its words and names in any case (`join "giftplanaccess"`); `ordered`'s case-sensitive pattern loses GiftAccess's only GiftPlanAccess edge, and the order does change (GiftAccess 13th, before GiftPlanAccess 20th; 54th and 19th unmutated, checked), but SQLite makes a view before what it reads exists: `views.sync` with the change, and with GiftAccess made first of all, both succeed and the view reads (checked in-process, nothing in `src/` touched). The judge ignores the order, so no test is stricter (notes 18).
- `x__gift__mutmut_95`: equivalent: SQL reads names in any case (`_for_recipient("G", "u")` in the others part).
- `x__gift__mutmut_97`: equivalent: SQL reads names in any case (`_for_recipient("g", "U")` in the others part).
- `x__gift__mutmut_99`: equivalent: SQL reads its words and names in any case (`group by g.id, a."userid"`).
- `x__gift__mutmut_100`: equivalent: SQL reads names in any case (`GROUP BY G.ID, A."USERID"`).

As in batches 1 and 2, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. Both functions run whenever the views are made, so every test reaches them (notes 28).

Proof: nothing of batch 3 is counted killed, so it needs none (notes 20); no CI run. Proof pending: memory unchanged (batch 1's ten; nothing new).

Doubts for the coordinator:
1. `x__gift__mutmut_85` is the second change (after batch 2's `x__person__mutmut_43`) that changes `ordered`'s graph, and the first that changes the order it gives; both make no difference to SQLite. If `ordered`'s ordering is kept as a rule (each view after what it reads), these two are killable only by a test reading view names in any case, stricter than `ordered`'s own pattern; I counted them equivalent per notes 18. Worth a `remove:`/`shape:` line for `ordered` itself when its batch comes up.

## Batch 4

Files: none (no test added: every change in `_donation` and `_organisation` is a case-only change to SQL text).

Counts (31): killed 0, standing 0, queued 31, bug 0, still left 0.

Queued (31):
- `x__donation__mutmut_17`: equivalent: SQL reads names in any case (`D.ID`; its AS "targetId" stays).
- `x__donation__mutmut_19`: equivalent: SQL reads names in any case (`d."ownerid"`; its AS "userId" stays).
- `x__donation__mutmut_20`: equivalent: SQL reads names in any case (`D."OWNERID"`; its AS stays).
- `x__donation__mutmut_31`: equivalent: SQL reads its words and names in any case (the owner's join); `ordered`'s case-sensitive pattern loses DonationAccess's AccessUser edge, but the order it gives is unchanged (checked).
- `x__donation__mutmut_33`: equivalent: SQL reads its words and names in any case (the owner part's WHERE).
- `x__donation__mutmut_34`: equivalent: SQL reads names in any case (the owner part's `D."EFFECTIVEDELETED"`).
- `x__donation__mutmut_56`: equivalent: SQL reads names in any case (`a."userid"`; its AS stays).
- `x__donation__mutmut_57`: equivalent: SQL reads names in any case (`A."USERID"`; its AS stays).
- `x__donation__mutmut_63`: equivalent: SQL reads names in any case (the readers part's FROM, alias `D`).
- `x__donation__mutmut_65`: equivalent: SQL reads its words and names in any case (the giving plan join).
- `x__donation__mutmut_66`: equivalent: SQL reads names in any case (the giving plan join, uppercased).
- `x__donation__mutmut_68`: equivalent: SQL reads its words and names in any case (the plan's year and deleted clause).
- `x__donation__mutmut_69`: equivalent: SQL reads its words and names in any case (the same clause, uppercased).
- `x__donation__mutmut_71`: equivalent: SQL reads its words and names in any case (`join "givingplanaccess"`); `ordered`'s case-sensitive pattern loses DonationAccess's only GivingPlanAccess edge and the order does change (DonationAccess 13th, before GivingPlanAccess 15th; 42nd unmutated, checked), but SQLite makes a view before what it reads exists: `create_all_sql` with the change, and with DonationAccess made first of all, both succeed and the view reads (checked in-process, nothing in `src/` touched). The judge ignores the order (notes 18), as batch 3's `x__gift__mutmut_85`.
- `x__donation__mutmut_72`: equivalent: as `x__donation__mutmut_71` (`JOIN "GIVINGPLANACCESS"`, uppercased; same order change, same check).
- `x__donation__mutmut_74`: equivalent: SQL reads its words and names in any case (the readers part's WHERE).
- `x__donation__mutmut_75`: equivalent: SQL reads names in any case (the readers part's `D."EFFECTIVEDELETED"`).
- `x__donation__mutmut_77`: equivalent: SQL reads its words and names in any case (`group by d.id, a."userid"`).
- `x__organisation__mutmut_17`: equivalent: SQL reads names in any case (`O.ID`; its AS "targetId" stays).
- `x__organisation__mutmut_19`: equivalent: SQL reads names in any case (`o."ownerid"`; its AS "userId" stays).
- `x__organisation__mutmut_20`: equivalent: SQL reads names in any case (`O."OWNERID"`; its AS stays).
- `x__organisation__mutmut_27`: equivalent: SQL reads its words and names in any case (the owner part's FROM).
- `x__organisation__mutmut_30`: equivalent: SQL reads its words and names in any case (the owner's join); `ordered` loses OrganisationAccess's AccessUser edge, order unchanged (checked).
- `x__organisation__mutmut_33`: equivalent: SQL reads its words and names in any case (the owner part's WHERE).
- `x__organisation__mutmut_37`: equivalent: SQL reads its words and names in any case (`MAX(A.WRITABLE)`).
- `x__organisation__mutmut_62`: equivalent: SQL reads its words and names in any case (the readers part's FROM).
- `x__organisation__mutmut_63`: equivalent: SQL reads names in any case (the readers part's FROM, alias `O`).
- `x__organisation__mutmut_65`: equivalent: SQL reads its words and names in any case (the giving plan join).
- `x__organisation__mutmut_66`: equivalent: SQL reads names in any case (the giving plan join, uppercased).
- `x__organisation__mutmut_74`: equivalent: SQL reads its words and names in any case (the readers part's WHERE).
- `x__organisation__mutmut_78`: equivalent: SQL reads names in any case (`GROUP BY O.ID, A."USERID"`).

As in batches 1 to 3, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. Both functions run whenever the views are made, so every test reaches them (notes 28). The in-process check (each change's function swapped into `WRITTEN`, `ordered` compared, every view made on an empty schema in `ordered`'s order and with the changed view first, `DonationAccess` and `OrganisationAccess` read) showed all 31 making and reading.

Proof: nothing of batch 4 is counted killed, so it needs none (notes 20); no CI run. Proof pending: memory unchanged (batch 1's ten; nothing new).

Doubts for the coordinator:
1. `x__donation__mutmut_71`/`72` are the third and fourth changes (after `x__person__mutmut_43` and `x__gift__mutmut_85`) that change `ordered`'s graph; like `x__gift__mutmut_85` they change the order it gives without SQLite caring. Same doubt as batch 3's: `ordered` itself may deserve a `remove:`/`shape:` line when its batch comes up.

## Batch 5

Files: `web/server/tests/test_leaks.py` (batch 1's base-view column test, `test_the_base_views_name_their_columns_as_every_rule_reads_them`, now reads every view of `access_views.BASES`, ReceiptTarget's five columns included; no new test function, no stubs).

Counts (34): killed 3 (killed (local), proof pending: memory), standing 0, queued 31, bug 0, still left 0.

Killed (3), each by the base-view column test (`PRAGMA table_info("ReceiptTarget")` reads `linkId, receiptId, userId, writable, carried`), as batch 1's `_access_user`/`_access_member` AS-name changes: `x__receipt_target__mutmut_16` (`"linkid"`, `"receiptid"`, `"userid"`), `x__receipt_target__mutmut_17` (`"LINKID"`, `"RECEIPTID"`, `"USERID"`), `x__receipt_target__mutmut_20` (`AS WRITABLE`). The loop's first SELECT names the view's columns; the gift and donation parts' SELECTs (37, 70) name nothing, a UNION taking its names from its first part.

Queued (31):
- `x__receipt_target__mutmut_22`: equivalent: SQL reads its words and names in any case (`or exists (select 1 from "accountshareeffective" as s`).
- `x__receipt_target__mutmut_23`: equivalent: SQL reads its words and names in any case (`U.LOCAL OR EXISTS (… "ACCOUNTSHAREEFFECTIVE" AS S`; the next line's `s.` is the same alias).
- `x__receipt_target__mutmut_25`: equivalent: SQL reads its words and names in any case (`and not s."effectivedeleted") as carried`; the column's name is unchanged).
- `x__receipt_target__mutmut_28`: equivalent: SQL reads its words and names in any case (the account kinds' FROM).
- `x__receipt_target__mutmut_32`: equivalent: SQL reads its words and names in any case (the account kinds' AccessUser join; `"AccessUser"` is still named in the gift and donation parts, so `ordered` keeps the edge).
- `x__receipt_target__mutmut_33`: equivalent: SQL reads names in any case (the same join, uppercased; edge kept as above).
- `x__receipt_target__mutmut_37`: equivalent: SQL reads names in any case (the gift part's select list; a UNION part names no column).
- `x__receipt_target__mutmut_39`: equivalent: SQL reads its words and names in any case (the gift part's `or exists (select 1 from "giftpersonseffective"`).
- `x__receipt_target__mutmut_42`: equivalent: SQL reads its words and names in any case (the gift plan join).
- `x__receipt_target__mutmut_43`: equivalent: SQL reads names in any case (the gift plan join, uppercased).
- `x__receipt_target__mutmut_46`: equivalent: SQL reads names in any case (`PL."OWNERID" = G."OWNERID"`).
- `x__receipt_target__mutmut_49`: equivalent: SQL reads names in any case (the gift plan share join).
- `x__receipt_target__mutmut_54`: equivalent: SQL reads its words and names in any case (the gift persons' WHERE).
- `x__receipt_target__mutmut_55`: equivalent: SQL reads names in any case (the same WHERE, uppercased).
- `x__receipt_target__mutmut_57`: equivalent: SQL reads its words and names in any case (the gift part's FROM and gift join).
- `x__receipt_target__mutmut_63`: equivalent: SQL reads its words and names in any case (the gift part's AccessUser join; edge kept by the other parts).
- `x__receipt_target__mutmut_64`: equivalent: SQL reads names in any case (the same join, uppercased).
- `x__receipt_target__mutmut_66`: equivalent: SQL reads its words and names in any case (the gift part's WHERE; `'gift'` was lowercase already).
- `x__receipt_target__mutmut_70`: equivalent: SQL reads its words and names in any case (the donation part's select list; a UNION part names no column).
- `x__receipt_target__mutmut_74`: equivalent: SQL reads its words and names in any case (the donation part's `OR EXISTS (SELECT 1 FROM "GIVINGPLANEFFECTIVE" AS PL`).
- `x__receipt_target__mutmut_76`: equivalent: SQL reads its words and names in any case (the giving plan share join).
- `x__receipt_target__mutmut_79`: equivalent: SQL reads its words and names in any case (the share's user, *Include receipts* and deleted clause).
- `x__receipt_target__mutmut_80`: equivalent: SQL reads names in any case (the same clause, uppercased).
- `x__receipt_target__mutmut_82`: equivalent: SQL reads its words and names in any case (`where pl."ownerid" = d."ownerid"`).
- `x__receipt_target__mutmut_85`: equivalent: SQL reads its words and names in any case (`and pl.year = cast(substr(d.date, 1, 4) as integer))`).
- `x__receipt_target__mutmut_86`: equivalent: SQL reads its words and names in any case (the same, uppercased; `SUBSTR` is `substr`).
- `x__receipt_target__mutmut_88`: equivalent: SQL reads its words and names in any case (the donation part's FROM and donation join).
- `x__receipt_target__mutmut_89`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__receipt_target__mutmut_92`: equivalent: SQL reads names in any case (`JOIN "DONATIONACCESS"`); `ordered`'s case-sensitive pattern loses ReceiptTarget's DonationAccess edge, but the order it gives is unchanged (checked).
- `x__receipt_target__mutmut_94`: equivalent: SQL reads its words and names in any case (the donation part's AccessUser join; edge kept by the other parts).
- `x__receipt_target__mutmut_95`: equivalent: SQL reads names in any case (the same join, uppercased).

As in batches 1 to 4, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. In-process check (each change's module compiled beside the real one, `ordered` compared, every view made on an empty schema in `ordered`'s order and with ReceiptTarget first of all, ReceiptTarget and ReceiptAccess read, ReceiptTarget's columns listed): all 34 make and read, `ordered`'s order is unchanged for all 34, and only 16, 17 and 20 change a column's name.

Scratch-copy trial (`test_leaks.py` whole against each change, the copy imported by absolute PYTHONPATH; the unchanged copy passed and a copy raising on import failed): 16, 17 and 20 killed, the 31 queued survived.

Proof: `_receipt_target` runs whenever the views are made (it is in `BASES`), so every test reaches its changes (notes 28): the three killed are "killed (local)" and go under proof pending: memory; the 31 queued need no proof (notes 20). No CI run.

Proof pending: memory: batch 1's ten (unchanged) and batch 5's three: `x__receipt_target__mutmut_16`, `x__receipt_target__mutmut_17`, `x__receipt_target__mutmut_20`. Nothing left unrun to carry into batch 6.

Doubts for the coordinator:
1. The three kills rest on batch 1's doubt 1 (a view's column names are its schema, though every reader in `src/` matches them in any case). If that ruling goes the other way, they move to `equivalent:` with the four of batch 1, and the test goes back to the three Access views.
2. Batch 5 changed a test, so per your instruction I stopped here; batches 6 and 7 are untouched.

## Batch 6

Files: none (no test added: every change in `_receipt` and `_receipt_link` is a case-only change to SQL text; both views are `_collapse`d, so their column names come from `_collapse` and none changes).

Counts (26): killed 0, standing 0, queued 26, bug 0, still left 0.

Queued (26):
- `x__receipt__mutmut_19`: equivalent: SQL reads names in any case (`r."ownerid"`; its AS "userId" stays).
- `x__receipt__mutmut_20`: equivalent: SQL reads names in any case (`R."OWNERID"`; its AS stays).
- `x__receipt__mutmut_28`: equivalent: SQL reads names in any case (the owner part's FROM, alias `R`).
- `x__receipt__mutmut_31`: equivalent: SQL reads names in any case (the owner's AccessUser join; `"AccessUser"` is still named in the documents part, so `ordered` keeps the edge).
- `x__receipt__mutmut_33`: equivalent: SQL reads its words and names in any case (the owner part's WHERE).
- `x__receipt__mutmut_51`: equivalent: SQL reads names in any case (the kept part's `R.ID`; its AS stays).
- `x__receipt__mutmut_53`: equivalent: SQL reads names in any case (`t."userid"`; its AS stays).
- `x__receipt__mutmut_54`: equivalent: SQL reads names in any case (`T."USERID"`; its AS stays).
- `x__receipt__mutmut_56`: equivalent: SQL reads names in any case (`T.WRITABLE`; its AS stays).
- `x__receipt__mutmut_66`: equivalent: SQL reads names in any case (`JOIN "RECEIPTTARGET"`); `ordered`'s case-sensitive pattern loses ReceiptAccess's only ReceiptTarget edge and the order does change (ReceiptAccess 79th, before ReceiptTarget 90th; 91st unmutated, checked), but SQLite makes a view before what it reads exists: every view made in the changed order, and with ReceiptAccess first of all, both succeed and the view reads (notes 18; as batch 3's `x__gift__mutmut_85`).
- `x__receipt__mutmut_86`: equivalent: SQL reads names in any case (the documents part's `R.ID`; its AS stays).
- `x__receipt__mutmut_91`: equivalent: SQL reads names in any case (`A.WRITABLE`; its AS stays).
- `x__receipt__mutmut_100`: equivalent: SQL reads its words and names in any case (the tax document join).
- `x__receipt__mutmut_104`: equivalent: SQL reads names in any case (`JOIN "TAXDOCUMENTACCESS"`); `ordered` loses ReceiptAccess's only TaxDocumentAccess edge, order unchanged (checked).
- `x__receipt__mutmut_106`: equivalent: SQL reads its words and names in any case (the documents part's AccessUser join; edge kept by the owner part).
- `x__receipt__mutmut_107`: equivalent: SQL reads names in any case (the same join, uppercased).
- `x__receipt__mutmut_109`: equivalent: SQL reads its words and names in any case (the documents part's WHERE and EXISTS).
- `x__receipt__mutmut_112`: equivalent: SQL reads its words and names in any case (the tax book share's FROM and WHERE).
- `x__receipt__mutmut_113`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__receipt__mutmut_116`: equivalent: SQL reads names in any case (`S."INCLUDERECEIPTS" AND NOT S."EFFECTIVEDELETED"`).
- `x__receipt_link__mutmut_17`: equivalent: SQL reads names in any case (`t."linkid"`; its AS "targetId" stays).
- `x__receipt_link__mutmut_21`: equivalent: SQL reads names in any case (`T."USERID"`; its AS stays).
- `x__receipt_link__mutmut_25`: equivalent: SQL reads names in any case (`T.WRITABLE`; its AS stays).
- `x__receipt_link__mutmut_30`: equivalent: SQL reads its words and names in any case (`from "receipttarget" as t`); `ordered` loses ReceiptLinkAccess's ReceiptTarget edge, order unchanged (checked).
- `x__receipt_link__mutmut_33`: equivalent: SQL reads its words and names in any case (the ReceiptAccess join); `ordered` loses ReceiptLinkAccess's ReceiptAccess edge, order unchanged (checked).
- `x__receipt_link__mutmut_34`: equivalent: SQL reads names in any case (the same join, uppercased; same edge, order unchanged).

As in batches 1 to 5, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. Both functions run whenever the views are made, so every test reaches them (notes 28).

In-process check (each change's module compiled beside the real one; `ordered`'s order and edges compared; every view made on an empty schema in the changed order and again with the changed view first; the changed view's columns compared in exact case; and the changed view's SELECT run on the `household` world beside the real one's, column names and rows compared): all 26 make and read, no column name changes, rows equal (ReceiptAccess and ReceiptLinkAccess 6 rows each). Two deliberately wrong changes (`AND NOT u.local`, a link's `deletable` 0) showed rows differing, so the check tells changes apart.

Proof: nothing of batch 6 is counted killed, so it needs none (notes 20); no CI run. Proof pending: memory unchanged (batch 1's ten, batch 5's three; nothing new). Nothing left unrun to carry into batch 7.

Doubts for the coordinator:
1. `x__receipt__mutmut_66` is the fifth change (after `x__person__mutmut_43`, `x__gift__mutmut_85`, `x__donation__mutmut_71`/`72`) that changes `ordered`'s graph and order without SQLite caring; same doubt as batches 3 and 4 about `ordered` itself.

## Batch 7

Files: none (no test added: every change in `_reimbursement`, `_transfer_match`, `_relationship` and `_wash_sale` is a case-only change to SQL text; each view's column names are `_cols`' AS names in its first SELECT, which no change touches).

Counts (37): killed 0, standing 0, queued 37, bug 0, still left 0.

Queued (37):
- `x__reimbursement__mutmut_3`: equivalent: SQL reads its words and names in any case (the first side's select list: `as "userid"` is read by the outer `"userId"` and `GROUP BY` in any case; the view's names are the outer `_cols`').
- `x__reimbursement__mutmut_4`: equivalent: SQL reads its words and names in any case (the same, uppercased: `AS RID`, `AS "USERID"`).
- `x__reimbursement__mutmut_10`: equivalent: SQL reads names in any case (the spending side's TransactionAccess join; `"TransactionAccess"` is still named on the payback side, so `ordered` keeps the edge).
- `x__reimbursement__mutmut_12`: equivalent: SQL reads its words and names in any case (the spending side's WHERE).
- `x__reimbursement__mutmut_13`: equivalent: SQL reads names in any case (`R."EFFECTIVEDELETED"`).
- `x__reimbursement__mutmut_18`: equivalent: SQL reads names in any case (the payback side's select list and FROM).
- `x__reimbursement__mutmut_20`: equivalent: SQL reads its words and names in any case (the payback side's TransactionAccess join; edge kept by the spending side).
- `x__reimbursement__mutmut_23`: equivalent: SQL reads its words and names in any case (the payback side's WHERE).
- `x__reimbursement__mutmut_24`: equivalent: SQL reads names in any case (`R."EFFECTIVEDELETED"`).
- `x__reimbursement__mutmut_27`: equivalent: SQL reads its words and names in any case (`both`'s CASE, lowercased).
- `x__reimbursement__mutmut_28`: equivalent: SQL reads its words and names in any case (`COUNT(*)`, `MIN(WRITABLE)`).
- `x__reimbursement__mutmut_31`: equivalent: SQL reads its words and names in any case (`mine`'s CASE, lowercased).
- `x__reimbursement__mutmut_32`: equivalent: SQL reads its words and names in any case (`MIN(MINE)`).
- `x__reimbursement__mutmut_48`: equivalent: SQL reads names in any case (the outer `RID`; its AS "targetId" stays).
- `x__reimbursement__mutmut_51`: equivalent: SQL reads names in any case (the outer `"USERID"`; its AS "userId" stays).
- `x__transfer_match__mutmut_3`: equivalent: SQL reads its words in any case (`o.writable and i.writable`).
- `x__transfer_match__mutmut_20`: equivalent: SQL reads names in any case (`M.ID`; its AS "targetId" stays).
- `x__transfer_match__mutmut_29`: equivalent: SQL reads names in any case (the FROM, alias `M`).
- `x__transfer_match__mutmut_31`: equivalent: SQL reads its words and names in any case (the out side's join; `"TransactionAccess"` is still named in the in side's, so `ordered` keeps the edge).
- `x__transfer_match__mutmut_32`: equivalent: SQL reads names in any case (the same join, uppercased).
- `x__transfer_match__mutmut_34`: equivalent: SQL reads its words and names in any case (the in side's join; edge kept by the out side's).
- `x__transfer_match__mutmut_35`: equivalent: SQL reads names in any case (the same join, uppercased).
- `x__transfer_match__mutmut_37`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__transfer_match__mutmut_38`: equivalent: SQL reads names in any case (`M."EFFECTIVEDELETED"`).
- `x__relationship__mutmut_6`: equivalent: SQL reads its words and names in any case (`or u."userid" in (select "userid" from "accessadmin")`); `ordered` loses RelationshipAccess's only AccessAdmin edge, order unchanged (checked).
- `x__relationship__mutmut_10`: equivalent: SQL reads its words and names in any case (`own`: `u."personid" in (r."person1id", r."person2id")`).
- `x__relationship__mutmut_34`: equivalent: SQL reads its words and names in any case (the FROM).
- `x__relationship__mutmut_35`: equivalent: SQL reads names in any case (the FROM, alias `R`).
- `x__relationship__mutmut_38`: equivalent: SQL reads names in any case (the first PersonAccess join; `"PersonAccess"` is still named in the second, so `ordered` keeps the edge).
- `x__relationship__mutmut_40`: equivalent: SQL reads its words and names in any case (the second PersonAccess join; edge kept by the first).
- `x__relationship__mutmut_41`: equivalent: SQL reads names in any case (the same join, uppercased).
- `x__relationship__mutmut_44`: equivalent: SQL reads names in any case (`JOIN "ACCESSUSER" AS U`; the `u.` in `mine` and `own` is the same alias); `ordered` loses RelationshipAccess's only AccessUser edge, order unchanged (checked).
- `x__relationship__mutmut_46`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__relationship__mutmut_47`: equivalent: SQL reads names in any case (`R."EFFECTIVEDELETED"`).
- `x__wash_sale__mutmut_16`: equivalent: SQL reads names in any case (`W.ID`; its AS "targetId" stays).
- `x__wash_sale__mutmut_18`: equivalent: SQL reads names in any case (`t."userid"`; its AS "userId" stays).
- `x__wash_sale__mutmut_19`: equivalent: SQL reads names in any case (`T."USERID"`; its AS stays).

As in batches 1 to 6, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. All four functions run whenever the views are made, so every test reaches them (notes 28).

In-process check (as batch 6's: each change's module beside the real one, `ordered` compared, every view made on an empty schema in the changed order and with the changed view first, columns compared in exact case, the changed view's SELECT run on the `household` world beside the real one's): all 37 make and read, no column name changes, rows equal (ReimbursementAccess 4 rows, TransferMatchAccess 1, RelationshipAccess 42, WashSaleAccess 1), `ordered`'s order unchanged for all 37.

Proof: nothing of batch 7 is counted killed, so it needs none (notes 20); no CI run. Proof pending: memory unchanged (batch 1's ten, batch 5's three; nothing new). Nothing left unrun to carry into batch 8.

Doubts for the coordinator: none new.

## Batch 8

Files: none (no test added: every change in `_alert`, `_learned`, `_import_mapping`, `_statement_layout`, `_tax_book_filer` and `_child_body` is a case-only change to SQL text or to a table or column name the SQL is built from; no view's column names change).

Counts (33): killed 0, standing 0, queued 33, bug 0, still left 0.

Queued (33):
- `x__alert__mutmut_20`: equivalent: SQL reads names in any case (`A."USERID"`; its AS "userId" stays).
- `x__alert__mutmut_47`: equivalent: SQL reads names in any case (the admins part's `m."userid"`; a UNION part names no column).
- `x__alert__mutmut_48`: equivalent: SQL reads names in any case (`M."USERID"`, as above).
- `x__alert__mutmut_55`: equivalent: SQL reads its words and names in any case (`from "alert" as a cross join "accessadmin" as m`); `ordered`'s case-sensitive pattern loses AlertAccess's only AccessAdmin edge and the order does change (AlertAccess 4th, before AccessAdmin 14th; 24th unmutated, checked), but SQLite makes a view before what it reads exists: every view made in the changed order, and with AlertAccess first of all, both succeed and the view reads (notes 18).
- `x__alert__mutmut_58`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__alert__mutmut_59`: equivalent: SQL reads names in any case (`A."USERID" IS NULL`).
- `x__alert__mutmut_61`: equivalent: SQL reads its words and names in any case (the held-as-owner subquery's FROM and WHERE).
- `x__alert__mutmut_62`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__alert__mutmut_64`: equivalent: SQL reads its words and names in any case (the `causeKey` clause; the `':'` literal is unchanged).
- `x__alert__mutmut_65`: equivalent: SQL reads names in any case (the same, uppercased; `':'` unchanged).
- `x__alert__mutmut_67`: equivalent: SQL reads its words and names in any case (`openedat is not null and x."resolvedat" is a."resolvedat"`).
- `x__alert__mutmut_68`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__learned__mutmut_19`: equivalent: SQL reads names in any case (`m."ownerid"`; its AS "userId" stays).
- `x__learned__mutmut_20`: equivalent: SQL reads names in any case (`M."OWNERID"`; its AS stays).
- `x__learned__mutmut_48`: equivalent: SQL reads names in any case (the writers part's `M.ID`; its AS stays).
- `x__learned__mutmut_50`: equivalent: SQL reads names in any case (`a."userid"`; its AS stays).
- `x__learned__mutmut_59`: equivalent: SQL reads names in any case (the AccountEffective join, uppercased).
- `x__learned__mutmut_67`: equivalent: SQL reads its words and names in any case (the writers part's WHERE).
- `x__learned__mutmut_68`: equivalent: SQL reads names in any case (`M."EFFECTIVEDELETED"`).
- `x__import_mapping__mutmut_3`: equivalent: SQL reads names in any case (`_learned("importmapping")` names `"importmappingEffective"`, the same view; the view's own name comes from the table, not from this argument).
- `x__statement_layout__mutmut_3`: equivalent: SQL reads names in any case (`"statementlayoutEffective"`, as above).
- `x__statement_layout__mutmut_4`: equivalent: SQL reads names in any case (`"STATEMENTLAYOUTEffective"`, as above).
- `x__tax_book_filer__mutmut_10`: equivalent: SQL reads names in any case (`_child_body("TAXBOOKFILER", …)` names `"TAXBOOKFILEREffective"`, the same view; the parent's `"TaxBookAccess"` is unchanged).
- `x__tax_book_filer__mutmut_15`: equivalent: SQL reads names in any case (`c."bookid"`).
- `x__tax_book_filer__mutmut_16`: equivalent: SQL reads names in any case (`c."BOOKID"`).
- `x__tax_book_filer__mutmut_35`: equivalent: SQL reads names in any case (the invited part's `f."userid"`; a UNION part names no column, and the view is `_collapse`d).
- `x__tax_book_filer__mutmut_43`: equivalent: SQL reads its words and names in any case (the invited part's FROM).
- `x__tax_book_filer__mutmut_46`: equivalent: SQL reads its words and names in any case (the invited part's AccessUser join); `ordered` loses TaxBookFilerAccess's only AccessUser edge, order unchanged (checked).
- `x__tax_book_filer__mutmut_47`: equivalent: SQL reads names in any case (the same join, uppercased; same edge, order unchanged).
- `x__tax_book_filer__mutmut_49`: equivalent: SQL reads its words and names in any case (the invited part's WHERE).
- `x__child_body__mutmut_7`: equivalent: SQL reads names in any case (`C.ID`; `_child_body` is TaxBookFiler's alone, `_collapse`d, so no column name changes).
- `x__child_body__mutmut_10`: equivalent: SQL reads names in any case (`P."USERID"`, as above).
- `x__child_body__mutmut_14`: equivalent: SQL reads its words and names in any case (the WHERE).

As in batches 1 to 7, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. All six functions run whenever the views are made, so every test reaches them (notes 28).

In-process check (as batch 6's): all 33 make and read, no column name changes, rows equal (AlertAccess 2 rows, TaxBookFilerAccess 14). The `household` world holds no import mapping or statement layout, so for `_learned`'s seven and the three of its callers the row comparison is of empty views; their changes are case-only all the same.

Proof: nothing of batch 8 is counted killed, so it needs none (notes 20); no CI run. Proof pending: memory unchanged (batch 1's ten, batch 5's three; nothing new). Nothing left unrun to carry into batch 9.

Doubts for the coordinator:
1. `x__alert__mutmut_55` is the sixth change that changes `ordered`'s order without SQLite caring (after `x__person__mutmut_43`, `x__gift__mutmut_85`, `x__donation__mutmut_71`/`72` and batch 6's `x__receipt__mutmut_66`); same doubt about `ordered` itself.

## Batch 9

Files: `web/server/tests/test_leaks.py` (one test, `test_a_removed_share_shows_to_who_it_reached_directly_or_through_an_active_group`, and two helpers: `undone`, a write in the shared `household` rolled back once read, and `view_rows`; no stubs: the entries are made by `activity.record`, as the Share dialog makes them).

Counts (40): killed 2 (killed (local), proof pending: memory), standing 0, queued 38, bug 0, still left 0.

Killed (2): `x__activity__mutmut_65` (`'$.granteeid'`) and `x__activity__mutmut_66` (`'$.GRANTEEID'`): a JSON path is read in its exact case, so the change finds no grantee in a removed group share's detail and the group's members lose the entry (S10.8). The test records three `share.removed` entries on jane's unshared account (to erin directly, to the active Helpers, to the inactive Former helpers) and pins every reader: erin and dave (a Helpers member) besides jane, no one for the inactive group.

Queued (38):
- `x__activity__mutmut_23`: equivalent: SQL reads names in any case (`E.ID`; its AS "targetId" stays).
- `x__activity__mutmut_25`: equivalent: SQL reads names in any case (`u."userid"`; its AS "userId" stays).
- `x__activity__mutmut_26`: equivalent: SQL reads names in any case (`U."USERID"`; its AS stays).
- `x__activity__mutmut_33`: equivalent: SQL reads its words and names in any case (the own part's AccessUser join, actor and owner).
- `x__activity__mutmut_34`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__activity__mutmut_42`: equivalent: SQL reads names in any case (the subjects parts' `E.ID`; a UNION part names no column, and the view is `_collapse`d).
- `x__activity__mutmut_44`: equivalent: SQL reads names in any case (the subjects parts' `a."userid"`).
- `x__activity__mutmut_45`: equivalent: SQL reads names in any case (`A."USERID"`).
- `x__activity__mutmut_54`: equivalent: SQL reads names in any case (the removed part's `E.ID`).
- `x__activity__mutmut_57`: equivalent: SQL reads names in any case (the removed part's `U."USERID"`).
- `x__activity__mutmut_59`: equivalent: SQL reads its words and names in any case (the removed part's AccessUser join).
- `x__activity__mutmut_60`: equivalent: SQL reads names in any case (the same, uppercased; the `u.` after it is the same alias).
- `x__activity__mutmut_68`: equivalent: SQL reads its words and names in any case (the group members' subquery); `ordered`'s case-sensitive pattern loses ActivityAccess's only AccessMember edge, order unchanged (checked).
- `x__activity__mutmut_69`: equivalent: SQL reads names in any case (the same, uppercased; same edge, order unchanged).
- `x__activity__mutmut_71`: equivalent: SQL reads its words in any case (`where`; the `'share.removed'` literal is unchanged).
- `x__activity__mutmut_80`: equivalent: SQL reads names in any case (the admins part's `E.ID`).
- `x__activity__mutmut_82`: equivalent: SQL reads names in any case (the admins part's `m."userid"`).
- `x__activity__mutmut_86`: equivalent: SQL reads names in any case (`CROSS JOIN "ACCESSADMIN" AS M`); `ordered` loses ActivityAccess's only AccessAdmin edge, order unchanged (checked).
- `x__activity__mutmut_88`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__activity__mutmut_89`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__activity__mutmut_91`: equivalent: SQL reads its words and names in any case (`or e."subjectkind" in (…)`; the literals were lowercase already).
- `x__user__mutmut_15`: equivalent: SQL reads names in any case (`X."USERID"`; its AS "targetId" stays).
- `x__user__mutmut_17`: equivalent: SQL reads names in any case (`u."userid"`; its AS "userId" stays).
- `x__user__mutmut_20`: equivalent: SQL reads its words and names in any case (the local part's FROM and join).
- `x__user__mutmut_21`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__user__mutmut_29`: equivalent: SQL reads names in any case (the remote part's `x."userid"`).
- `x__user__mutmut_35`: equivalent: SQL reads its words and names in any case (the remote part's FROM and join).
- `x__user__mutmut_36`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__user__mutmut_55`: equivalent: SQL reads names in any case (the admins part's `m."userid"`).
- `x__user__mutmut_56`: equivalent: SQL reads names in any case (`M."USERID"`).
- `x__user__mutmut_63`: equivalent: SQL reads its words and names in any case (`from "usereffective" as x cross join "accessadmin" as m`); `ordered` loses UserAccess's only AccessAdmin edge and the order does change (UserAccess 3rd; 23rd unmutated, checked), but SQLite makes a view before what it reads exists: every view made in the changed order, and with UserAccess first of all, both succeed and the view reads (notes 18).
- `x__user__mutmut_64`: equivalent: as `x__user__mutmut_63` (uppercased; same order change, same check).
- `x__user__mutmut_66`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__user__mutmut_84`: equivalent: SQL reads names in any case (the own part's `u."userid"` as "targetId").
- `x__user__mutmut_85`: equivalent: SQL reads names in any case (`U."USERID"`).
- `x__user__mutmut_87`: equivalent: SQL reads names in any case (`u."userid"` as "userId").
- `x__user__mutmut_90`: equivalent: SQL reads names in any case (`U.LOCAL` as "writable").
- `x__user__mutmut_96`: equivalent: SQL reads its words and names in any case (the own part's FROM).

As in batches 1 to 8, the equivalents could take `# pragma: no mutate` (as `_activity`'s categories lines already do); that's a mark, so queued. Both functions run whenever the views are made, so every test reaches them (notes 28).

In-process check (as batch 6's): all 40 make and read, no column name changes, rows equal on the `household` (ActivityAccess 56 rows, UserAccess 49); the household holds no group share's removal, so 65 and 66 differ only on the test's rows. Scratch-copy trial (the batch-9 to 11 tests against each change, the copy imported by absolute PYTHONPATH; the unchanged copy passed, a copy raising on import failed): 65 and 66 killed, the 38 queued survived.

Proof: `_activity` runs whenever the views are made, so every test reaches its changes (notes 28): the two killed are "killed (local)" under proof pending: memory, and the 38 queued need no proof (notes 20). No CI run.

Proof pending: memory: batch 1's ten, batch 5's three, and batch 9's two: `x__activity__mutmut_65`, `x__activity__mutmut_66`. Nothing left unrun to carry into batch 10.

Doubts for the coordinator:
1. `undone` writes inside the module's shared `household` and rolls back (an exception of its own through `db.tx`), so the world the other tests read never changes; a function-scoped world would cost a seed per test.
2. `x__user__mutmut_63`/`64` are the seventh and eighth changes that change `ordered`'s order without SQLite caring (batch 11 weighs `ordered` itself).

## Batch 10

Files: `web/server/tests/test_leaks.py` (one new test, `test_a_connection_is_its_owners_to_configure_and_its_state_the_admins_to_read`, on the household's three connections; batch 1's `test_a_per_user_view_declared_configurable_gives_its_user_configurable` now also reads `_per_user_body` on Tag's rows, declared each way; no stubs).

Counts (38): killed 3 (killed (local), proof pending: memory), standing 0, queued 35, bug 0, still left 0.

Killed (3): `x__per_user_body__mutmut_2` (`and False`: a Connection's owner loses `configurable`, its credentials; schema.md §7.1 names it), by the Connection test (each connection: its owner (1,1,0,1,1), every other admin (0,0,0,0,0)) and the declared-configurable test; `x__per_user_body__mutmut_3` (`or True`) and `x__per_user_body__mutmut_5` (`"XX0XX"`, no such column) by the declared-configurable test's undeclared case.

Also queued beside a kill (notes 3), not counted again:
- `x__per_user_body__mutmut_3/5`: shape: `_per_user_body`'s one caller (`_connection`) always passes True, and it repeats `_per_user` (but for `_src`); Connection's owner part could be `_per_user` with the configurable its declaration gives (`Seen.configurable`'s comment already names Connection).

Queued (35):
- `x__group__mutmut_17`: equivalent: SQL reads names in any case (`G.ID`; its AS "targetId" stays).
- `x__group__mutmut_19`: equivalent: SQL reads names in any case (`u."userid"`; its AS "userId" stays).
- `x__group__mutmut_27`: equivalent: SQL reads its words and names in any case (the readers' FROM and join); `ordered` loses GroupAccess's only AccessUser edge, order unchanged (checked).
- `x__group__mutmut_28`: equivalent: SQL reads names in any case (the same, uppercased; same edge, order unchanged).
- `x__group__mutmut_30`: equivalent: SQL reads its words and names in any case (the readers' WHERE).
- `x__group__mutmut_31`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__group__mutmut_50`: equivalent: SQL reads names in any case (the admins part's `m."userid"`; a UNION part names no column).
- `x__group__mutmut_58`: equivalent: SQL reads its words and names in any case (the admins part's FROM and AccessAdmin join); `ordered` loses GroupAccess's only AccessAdmin edge and the order does change (GroupAccess 5th; 26th unmutated, checked), but SQLite makes a view before what it reads exists: every view made in the changed order, and with GroupAccess first of all, both succeed and the view reads (notes 18).
- `x__group__mutmut_59`: equivalent: as `x__group__mutmut_58` (uppercased; same order change, same check).
- `x__group__mutmut_61`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__group__mutmut_62`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__share__mutmut_7`: equivalent: SQL reads names in any case (`_src(table, "S")`: `AS S` and `NOT S."effectiveDeleted"` beside the select's `s.`, the same alias; eight share views compared).
- `x__share__mutmut_24`: equivalent: SQL reads names in any case (`S.ID`; its AS stays).
- `x__share__mutmut_26`: equivalent: SQL reads names in any case (`a."userid"`; its AS stays).
- `x__share__mutmut_27`: equivalent: SQL reads names in any case (`A."USERID"`; its AS stays).
- `x__share__mutmut_33`: equivalent: SQL reads names in any case (`A.MINE`; its AS stays).
- `x__share__mutmut_53`: equivalent: SQL reads names in any case (the direct part's `u."userid"`).
- `x__share__mutmut_78`: equivalent: SQL reads names in any case (the grouped part's `m."userid"`).
- `x__share__mutmut_79`: equivalent: SQL reads names in any case (`M."USERID"`).
- `x__admins_and_readers__mutmut_28`: equivalent: SQL reads its words and names in any case (the readers' WHERE).
- `x__admins_and_readers__mutmut_29`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__admins_and_readers__mutmut_46`: equivalent: SQL reads names in any case (the admins part's `T.ID`; a UNION part names no column).
- `x__admins_and_readers__mutmut_48`: equivalent: SQL reads names in any case (`m."userid"`).
- `x__admins_and_readers__mutmut_49`: equivalent: SQL reads names in any case (`M."USERID"`).
- `x__admins_and_readers__mutmut_57`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__connector__mutmut_3`: equivalent: SQL reads names in any case (`_admins_and_readers("connector")` names `"connectorEffective"`, the same view; the view's own name comes from the table).
- `x__connector__mutmut_4`: equivalent: as above (`"CONNECTOREffective"`).
- `x__connection__mutmut_12`: equivalent: SQL reads names in any case (`_per_user_body`'s key `"ownerid"`: `t."ownerid"`, its AS "userId" stays).
- `x__connection__mutmut_34`: equivalent: SQL reads names in any case (the admins part's `M."USERID"`).
- `x__connection__mutmut_41`: equivalent: SQL reads its words and names in any case (`from "connectioneffective" as t cross join "accessadmin" as m`); `ordered` loses ConnectionAccess's only AccessAdmin edge and the order does change (ConnectionAccess 8th; 32nd unmutated, checked), but SQLite makes the view regardless (checked as above; notes 18).
- `x__connection__mutmut_44`: equivalent: SQL reads its words and names in any case (the admins part's WHERE).
- `x__connection__mutmut_45`: equivalent: SQL reads names in any case (the same, uppercased).
- `x__per_user_body__mutmut_21`: equivalent: SQL reads names in any case (`T.ID`; its AS stays).
- `x__per_user_body__mutmut_28`: equivalent: SQL reads its words and names in any case (the WHERE).
- `x__per_user_body__mutmut_29`: equivalent: SQL reads names in any case (the same, uppercased).

As in batches 1 to 9, the equivalents could take `# pragma: no mutate`; that's a mark, so queued. All six functions run whenever the views are made, so every test reaches them (notes 28).

In-process check (as batch 6's): all 38 make and read, no column name changes; rows equal on the `household` (GroupAccess 17 rows, the eight share views 33, ConnectorAccess and LinkAccess 5 each, ConnectionAccess 7) except `x__per_user_body__mutmut_2`'s ConnectionAccess; 3 and 5 change no view (no caller passes False). Scratch-copy trial (as batch 9's): 2, 3 and 5 killed, the 35 queued survived.

Proof: every function here runs whenever the views are made (notes 28): the three killed are "killed (local)" under proof pending: memory, the 35 queued need no proof (notes 20). No CI run.

Proof pending: memory: batch 1's ten, batch 5's three, batch 9's two, and batch 10's three: `x__per_user_body__mutmut_2`, `x__per_user_body__mutmut_3`, `x__per_user_body__mutmut_5`. Nothing left unrun to carry into batch 11.

Doubts for the coordinator:
1. `x__group__mutmut_58`/`59` and `x__connection__mutmut_41` are three more changes of `ordered`'s order without SQLite caring (eleven in all); batch 11 weighs `ordered` itself.

## Batch 11

Files: `web/server/tests/test_leaks.py` (batch 1's `test_a_per_user_view_declared_configurable_gives_its_user_configurable` now reads `select_sql` of Tag declared configurable and not, in place of calling `_per_user`; no stubs).

Counts (14): killed 1 (killed (local), proof pending: memory), standing 0, queued 13, bug 0, still left 0.

Killed (1): `x_select_sql__mutmut_37` (`_per_user(table, how.key, None)`: a per-user table declared configurable would give its user no `configurable`), by the declared-configurable test, which still kills batch 1's `_per_user` 9 and 10 (proven on batch 2's run with the test as it was; trial: both killed by it as it is now).

Also queued beside a kill (notes 3), not counted again:
- `x_select_sql__mutmut_37`: shape: no table is declared per-user and configurable (as batch 1's `x__per_user__mutmut_9`), so `how.configurable` is always False here.

Queued (13):
- `x__linked_item__mutmut_17`: equivalent: SQL reads names in any case (`I.ID`; its AS "targetId" stays).
- `x__linked_item__mutmut_19`: equivalent: SQL reads names in any case (`u."userid"`; its AS "userId" stays).
- `x__linked_item__mutmut_20`: equivalent: SQL reads names in any case (`U."USERID"`; its AS stays).
- `x__linked_item__mutmut_30`: equivalent: SQL reads its words and names in any case (the viewers' AccessUser join, `json_each`'s `value`); `ordered` loses LinkedItemAccess's only AccessUser edge, order unchanged (checked).
- `x__linked_item__mutmut_31`: equivalent: SQL reads names in any case (the same, uppercased: `V.VALUE`, `U.LOCAL`; same edge, order unchanged).
- `x__linked_item__mutmut_48`: equivalent: SQL reads names in any case (the admins part's `I.ID`; a UNION part names no column).
- `x__linked_item__mutmut_50`: equivalent: SQL reads names in any case (`m."userid"`).
- `x__linked_item__mutmut_58`: equivalent: SQL reads its words and names in any case (`from "linkeditem" as i cross join "accessadmin" as m`); `ordered` loses LinkedItemAccess's only AccessAdmin edge and the order does change (LinkedItemAccess 9th; 35th unmutated, checked), but SQLite makes the view regardless: every view made in the changed order, and with LinkedItemAccess first, both succeed and the view reads (notes 18).
- `x__linked_item__mutmut_59`: equivalent: as `x__linked_item__mutmut_58` (uppercased; same order change, same check).
- `x_ordered__mutmut_5`: equivalent: `split(None, 1)` keeps the `"<name>" AS` header in what `_NAMES` reads, and `n != name` drops the view's own name again: the same graph and order (checked).
- `x_ordered__mutmut_14`: equivalent: every name `_NAMES` finds in a view's body is a view (`n in sql` is always true) and no body names its own view, so `or` gives the same graph and order (checked); both guards hold for every view today.
- `x_ordered__mutmut_15`: remove: `ordered`'s graph is not needed. The change drops every edge, so views are made in `all_sql`'s order (bases, then tables), and every view is still made and reads (checked: all 92 views made on an empty schema in that order and in its reverse, then each read); SQLite makes a view before what it reads exists, as the thirteen order changes of batches 2–11 showed (`x__person__mutmut_43`, `x__gift__mutmut_85`, `x__donation__mutmut_71`/`72`, `x__receipt__mutmut_66`, `x__alert__mutmut_55`, `x__user__mutmut_63`/`64`, `x__group__mutmut_58`/`59`, `x__connection__mutmut_41`, `x__linked_item__mutmut_58`/`59`). `create_all_sql` could return `all_sql`'s values; `ordered`, `_NAMES` and the `TopologicalSorter` import would go. (If the order is kept as a rule instead, its pattern should read names in any case, which would also make the thirteen killable.)
- `x_drop_all_sql__mutmut_6`: equivalent: SQL reads its words in any case (`select name from sqlite_master where type = 'view'`; the `'view'` literal is unchanged).

As in batches 1 to 10, the case-only equivalents could take `# pragma: no mutate`; that's a mark, so queued. Every function here runs whenever the views are made, or (`drop_all_sql`) whenever they are made again (notes 28).

In-process check (as batch 6's): all 14 make and read, no column name changes, rows equal (LinkedItemAccess 11 rows); `select_sql` 37 and `ordered` 5, 14 change no view and no order; `ordered` 15 changes the order and every view is made in it. Scratch-copy trial (as batch 9's): `select_sql` 37 killed, the 13 queued survived.

Proof: `select_sql` runs whenever the views are made (notes 28): its kill is "killed (local)" under proof pending: memory; the 13 queued need no proof (notes 20). No CI run.

Proof pending: memory (the lane's whole list, 19, each killed in a scratch-copy trial):
- batch 1 (10): `x_has_view__mutmut_9`, `x_has_view__mutmut_10`, `x_has_view__mutmut_14`, `x__cols__mutmut_12`, `x__cols__mutmut_15`, `x__cols__mutmut_16`, `x__access_user__mutmut_3`, `x__access_user__mutmut_5`, `x__access_user__mutmut_6`, `x__access_member__mutmut_3`;
- batch 5 (3): `x__receipt_target__mutmut_16`, `x__receipt_target__mutmut_17`, `x__receipt_target__mutmut_20`;
- batch 9 (2): `x__activity__mutmut_65`, `x__activity__mutmut_66`;
- batch 10 (3): `x__per_user_body__mutmut_2`, `x__per_user_body__mutmut_3`, `x__per_user_body__mutmut_5`;
- batch 11 (1): `x_select_sql__mutmut_37`.

Doubts for the coordinator:
1. `ordered` (`x_ordered__mutmut_15`) is queued `remove:` rather than killed by a test of its docstring's rule (each view after what it reads): SQLite, the judge, ignores the order (notes 18). `views.ordered` (the Effective views, lane 26's module) has the same shape and may want the same look.

## Batch 34

`moolakata/store/cli.py` `register` (29) and `_shell` (11), from the re-run at 242f5840 (pguerrant 47450032123); the module's code is the same on the branch (`git diff 242f5840 HEAD` empty for `src/`).

Files: `web/server/tests/test_store_cli_help.py` (new: `db --help`, `db verify-backup --help` and `db restore --help` through `main.parser()`, whitespace-normalized with `NO_COLOR`, as `test_keys_help_says_what_each_command_and_switch_does` does for `keys`); `web/server/tests/test_store_cli_shell.py` (new: `_shell` on a real config file given as `--config`, run as the container's first process: y, " Y ", yes, YES go on with the asked question's text pinned, the shell opened on that config with the phrase, `db.shell` queued; "", n, no, yy stop with 1, nothing opened or queued). Stubs: `maintenance.shell` (the interactive SQL prompt), `read_phrase` (the terminal), `os.getpid` and `input`; `configured` is real (not stubbed, unlike `test_store_cli.py`'s fixture), so `configured(None)` and `shell(None, …)` are told apart.

Counts (40): killed 40, standing 0, queued 0, bug 0, still left 0.

Killed (40): `register` 3, 5, 8, 9, 15, 17, 20–22, 25, 27, 30, 31, 34, 36, 39, 40, 43, 46, 50, 51, 55, 57, 60, 61, 63, 65, 68, 69 (every command's and path's help text, as the operator reads it); `_shell` 2 (the config `--config` names), 6–12 (the question asked before going on, its `[y/N]` default included), 15, 16 (`y` goes on), 28 (the shell opened on that config).

Proof: `EpiphanySoft/MoolaKata:48238750178`: killed 40. A scratch-copy trial (unchanged copy passes, a broken copy fails) also showed all 40 killed.

Doubts for the coordinator:
1. The help strings are pinned as what the host's operator reads (S15.4.7 names the commands), following `keys`' merged help test and lane 1x's `main` help test; if help text is ruled unread, `test_store_cli_help.py` goes and its 28 become `equivalent:` ("unread text").

## Batch 35

`moolakata/store/cli.py` `_backup` (9), `_verify_backup` (6) and `_restore` (13), from the re-run at 242f5840 (pguerrant 47450032123); the module's code is the same on the branch.

Files: `web/server/tests/test_store_cli_stopped.py` (new: four tests, each on a real config file given as `--config` and the `store` fixture's data folder; `configured` real). Stubs: `read_phrase` only (the terminal; a prompt naming the replaced keyring is answered with that keyring's phrase) and `input`. Backups, the rotation, its re-encryption at the unlock and the restore are all real.

Counts (28): killed 22, standing 0, queued 6, bug 0, still left 0.

Killed (22):
- `_backup` 2 (the config `--config` names), 27 (the refusal beside a server holding the folder, its whole text), 32, 35, 36 (read only: a re-encryption a rotation left pending is refused, not run, and no backup is made);
- `_verify_backup` 2, 6, 9, 10 (the folder named is the one checked: a backup moved off the backup folder, which is left empty, verifies and is named);
- `_restore` 2, 4, 6, 7, 8, 12, 13, 14, 17, 18, 42, 43, 44 (a backup from before a rotation and its re-encryption, restored under its own phrase: the question's whole prompt with ` [y/N] `, " Yes " goes on, the replaced keyring's phrase asked with its prompt, the keyring and the receipts back under the backup's keys, both printed lines, `db.restore` queued).

Queued (6):
- `x__backup__mutmut_4`: mark: `host.client`'s `timeout=600` for a backup through the running server is a wait chosen in code, named by no requirement (notes 14); `None` waits without end.
- `x__backup__mutmut_6`: mark: as 4 (the client's default 30 s).
- `x__backup__mutmut_7`: mark: as 4 (601 s).
- `x__backup__mutmut_42`: equivalent: unread text: the `unscoped=` reason; `None` leaves the session unscoped, and `settings.get` marks its own statement unscoped, so the read is the same.
- `x__verify_backup__mutmut_27`: remove: `made` is never None here: `verify_backup` has already run `check_backup`, which reads the folder's `manifest.json`, so `made_of` either returns its time or refuses; `if made else ""` (the no-manifest case, a pre-upgrade `.db`) is never reached. `when` could be the f-string alone.
- `x__verify_backup__mutmut_28`: remove: as 27 (the `else ""` branch).

Proof: `EpiphanySoft/MoolaKata:48246509889`: killed 22, survived 6 (the six queued). A scratch-copy trial (unchanged copy passes, a broken copy fails) showed the same.

Doubts for the coordinator:
1. Speed: the backup test that refuses runs in about 0.1 s and the pending-re-encryption one under a second, but the verify test takes about 2.3 s and the restore test about 4.7 s (`--durations`, one worker). The floor is sqlcipher: a backup's export and verify is about 1 s, a restore re-verifies it, and the restore test's re-encryption (needed for the replaced keyring's phrase to be asked, `_restore` 14) about 2 s more. The existing `test_store_cli.py` verify test (2.3 s) and `test_store.py`'s re-encryption restore (4.9 s) cost the same. I counted them killed; if over a second rules them `slow:`, the verify test's 4 and the restore test's 13 move to `slow:` (a cheaper restore without the re-encryption would still kill 12 of the 13, all but 14).

## Batch 36

`moolakata/store/tables/accounts.py` `_in` (7, all "no tests": it runs only as the module's tables are declared, at import), from the re-run at 242f5840 (pguerrant 47450032123, job store.n-4); the module's code was the same on the branch.

Files: `web/server/tests/test_store_tables_accounts.py` (new: each of the module's nine enumerated columns, Category.kind to TransferMatch.state, takes each listed value and refuses another, its first value uppercased and with a trailing space, under `CHECK constraint failed: ck_<Table>_<name>`, built in a plain in-memory SQLite table from the declared CHECK; and the migrated database (`db` fixture) carries each as `CONSTRAINT "<name>" CHECK (<the declared text>)`. No stubs); `web/server/src/moolakata/store/tables/accounts.py` (`_in`'s two lines marked `# pragma: no mutate`, the reason on the line above: run only at import, its result tested in that file).

Counts (7): killed 0, standing 7, queued 0, bug 0, still left 0.

Standing (7), the import-time kind: `x__in__mutmut_1` to `x__in__mutmut_7` (the listed values' text, the CHECK's text and its name). An in-process trial (each change applied to a scratch copy of the unmarked module, imported ahead of the installed one; the unchanged copy passes, a broken one fails) showed the test failing on all seven.

Proof: none (notes 20: nothing counted killed; the changes run only at import, so a proof shows them "no tests", and with the mark they are no longer made).

Doubts for the coordinator:
1. Notes 36: none of the walk issues (#838–#842, #755) changes what this lane's earlier tests state (access views, `db` commands), so nothing restated.

## Batch 37

`moolakata/store/repos/ledger.py` `_load` (3), `_carried_in` (6), `class_by_symbol` (1), `instrument` (6) and `keep_anchor` (5), from the fresh runs at 242f5840 (pguerrant 47450032123 + 48238275503); the module's code is the same on the branch (`git diff 242f5840 HEAD` touches only `tables/accounts.py`'s batch-36 mark in `src/`).

Files (new, one per function, notes 42): `web/server/tests/test_repos_ledger_load.py` (a deleted account's ledger reads only its own live lots: a lot deleted on its own and a hand-made lot of another account naming its transaction stay out), `test_repos_ledger_carried_in.py` (a pair of two instruments carries nothing though the shares out are held; of two source accounts the deleted one carries nothing and the other still does, each deleted in turn so the deleted one is read first in one of the two, whatever the row order; a raw ledger carries its pairs' lots raw, the stored wash sale made by `washes.recompute`), `test_repos_ledger_class_by_symbol.py` (None, "" and blanks are `other`), `test_repos_ledger_instrument.py` (a CUSIP finds its instrument under another symbol or none, making no other; a deleted one is not found, a new one is made under the file's symbol), `test_repos_ledger_keep_anchor.py` (the anchor carries its import and maker, notes 13a; a deleted one of the same day and source is not found again). No stubs; records built by hand in the `unscoped` session, wash sales by the real `washes.recompute`. Each test file runs in under 0.2 s a test after the server's setup.

Counts (21): killed 17, standing 0, queued 4, bug 0, still left 0.

Killed (17): `_load` 29, 30; `_carried_in` 27, 42, 46; `class_by_symbol` 4 (differs for no symbol, not for placeholder-equal data, so not notes 13b); `instrument` 2, 4, 5, 7, 8, 10; `keep_anchor` 10, 23, 24, 30, 31.

Queued (4):
- `x__load__mutmut_117`: equivalent: `averaged` is read only at a sale or transfer out of the ledger's own transactions (`lots._transaction`, also through `holdingcheck.held_on`), whose instruments are all in `held`; funds and coins not held are never asked about.
- `x__carried_in__mutmut_16`: equivalent: a deleted transfer out is not in its account's loaded transactions, so never in that ledger's `moved`; `o.id in moved` drops it whatever the filter.
- `x__carried_in__mutmut_17`: equivalent: `moved` is keyed only by transfers out (`_consume` with `realize=False` is reached only for `transfer-out`), so a partner of any other kind carries nothing either way.
- `x__carried_in__mutmut_53`: mark: the chain depth (`depth > 4`, a step of 1) is a limit chosen in code against cycles; no requirement names how many accounts deep (notes 14).

Proof: `dongryphon/MoolaKata:48340628785`: killed 17, survived 4 (the four queued). A scratch-copy trial (unchanged copy passes, a broken copy fails) showed the same.

Doubts for the coordinator:
1. `_carried_in` 46 (raw passed down): killed by a direct test of the docstring's rule (a raw ledger leaves wash sales out, of the lots it carries in too). Through the one raw caller, `washes._recompute`, it matters only for a pair from an account outside the household (a shared account of another owner, paired by hand through `_transfer_with` with write access): that source's stored wash sales are final, not being worked out, so leaving them out of the carried basis may understate it. Owner's call whether raw should stop at the household's edge; if so, the test's rule changes.
2. `_load` 29 is a second guard (a lot's account is its transaction's), killed by a hand-made row per notes 22; no `remove:` line.

## Batch 38

`moolakata/store/repos/ledger.py` `keep_position` (24), `_option` (12) and `apply_import` (1), from the fresh runs at 242f5840 (pguerrant 47450032123 + 48238275503); the module's code is the same on the branch.

Files (new, one per function, notes 42): `web/server/tests/test_repos_ledger_keep_position.py` (a check kept once a day and instrument, or label for an unknown security, new figures replacing; a holding kept once a day and instrument, never for cash or no shares; both carry their import; a deleted check or holding is not found again, kept anew), `test_repos_ledger_option.py` (through `apply_import`: a contract holds the shares the file gives, else 100; an adjusted root is not named against a put of the same expiry, a call of another expiry or an adjusted call of the same root, and `FDX1` is named against the FDX call, its whole warning; a deleted adjusted contract is not the one a file's trade takes). No stubs; contracts made by `options.contract` and `adjust.adjusted_contract`, held by a buy-to-open.

Counts (37): killed 33, standing 0, queued 4, bug 0, still left 0.

Killed (33): `keep_position` 8, 10, 15, 17, 18, 24, 30, 53, 54, 56, 57, 58, 60, 62, 63, 64, 65, 68, 69, 70, 73, 74, 83, 90 (57's "XXcashXX" differs for every real cash flag, so not notes 13b); `_option` 16, 22, 23, 24, 39, 53, 64, 65, 70.

Queued (4):
- `x__option__mutmut_4`: equivalent: `parse_occ("XXXX")` is None as `parse_occ("")` is (no OCC ticker), so a name missing goes on to the next either way.
- `x__option__mutmut_71`: equivalent: differs only when the root is "XXXX" (notes 13b), and an adjusted root ends in a digit (`ADJUSTED_ROOT`), so never.
- `x__option__mutmut_92`: equivalent: `break` leaves the loop for the function's `return None`; `return` returns the same None.
- `x_apply_import__mutmut_5`: equivalent: unread text: the `as_server` reason (notes 4).

Proof: `dongryphon/MoolaKata:48347530297`: killed 33, survived 4 (the four queued). A scratch-copy trial (unchanged copy passes, a broken copy fails) showed the same.

Doubts for the coordinator: none.

## Batch 39

`moolakata/store/repos/ledger.py` `_apply_import` (87), from the fresh runs at 242f5840 (pguerrant 47450032123, job store.n-3, and 48238275503, jobs store.n-3.r1-1..7); the module's code is the same on the branch (`git diff 242f5840 HEAD` empty for `repos/ledger.py`).

Files (new, notes 42): `web/server/tests/test_repos_ledger_apply_import.py` (23 tests through `apply_import` with `ParsedFile`s built in the test: the file name kept to 200 characters; an exchange's "other" a coin, a brokerage's kept; only a CSV's "other" classed by its symbol; a security the file doesn't call an option no contract, whatever its ticker; a new instrument's name and CUSIP; the live row found beside a deleted one of the same id, whichever was kept first; a deleted stock trade not one imported before; a typed transfer half only a live typed one, taking the file's id; deleted rows counted matched and the file read on; changed amounts counted and a running balance taken; a loan's row kept out by another import matched once; added rows made by the importer; an end left to settle by hand leaving the next settled; an end settled counted and made by the importer; a 2:1 split taking the held call to two at half the strike, its carrying rows by the importer; a ratio on a buy adjusting nothing; an OFX balance kept as "ofx" with its import; an account kept by snapshots holding the positions with no check (one deleted trade is none, another account's are not its); a traded account's checks labelled by symbol to 200 characters past an unknown security; transfers linked and counted; the Activity entry whole (notes 43); wash sales worked out again; shares moved offered as a pair). No stubs; records built by hand in the `unscoped` session or by earlier imports, options by the real `settle` and `adjust.with_split`, wash sales by `washes.recompute`, pairs by `bitcoin.transfers.propose`. The file runs whole in about 7 s on one worker, server setup included.

Counts (87): killed 83, standing 0, queued 4, bug 0, still left 0.

Killed (83): 22, 32–36, 39, 52, 56–66, 68, 73, 75, 80, 83, 89, 107, 108, 181, 184–187, 193, 199, 222, 223, 225, 236, 263, 264, 268, 283–288, 290, 299, 312, 320, 326, 327, 337, 340, 357, 359, 363, 367–369, 381–385, 389–393, 395–399, 401–404, 407, 411, 415 (the "XX…XX" changes of `"crypto"`, `"other"`, `"csv"`, the Activity kind, subject kind and detail keys differ for every real value, so not notes 13b).

Also queued beside a kill (notes 3), not counted again:
- `x__apply_import__mutmut_284`, `x__apply_import__mutmut_285`: shape: only a split row carries a ratio (`ofx.py`'s split reader; `parsed.from_json` takes one on any row), so a ratio on a buy, the one data telling these apart, is made by no reader; killed by a direct test of the rule that only a split takes the options with it.

Queued (4):
- `x__apply_import__mutmut_121`: remove: `_keeping`'s `but` (this is its only caller): the import being applied is new, and its rows left out are added only after `kept_out` is counted, so it keeps none then and leaving it in changes nothing; the filter could go.
- `x__apply_import__mutmut_138`: shape: `instruments` is keyed by the file's security keys, so `.get(None)` is None as the `else` is; only a security keyed "" with a row naming "" tells them apart, which `parsed.from_json` lets through and no reader makes. Refusing an empty key there would make it impossible.
- `x__apply_import__mutmut_356`: remove: an instrument's symbol is never blank (`instrument()`, its only maker, names one by its symbol, CUSIP, name or "?"; the column is NOT NULL), so the label's `or inst.name or ""` is never reached.
- `x__apply_import__mutmut_358`: remove: as 356 (the `""` after a blank symbol and name).

Proof: `dongryphon/MoolaKata:48358281566`: killed 83, survived 4 (the four queued). A scratch-copy trial (unchanged copy passes, a broken copy fails) showed the 83 killed and the 4 queued surviving.

Doubts for the coordinator:
1. `x__apply_import__mutmut_39`: killed by pinning that the class the file gives decides (a security the file calls an equity stays one, no contract, though its ticker reads as an OCC one). Both readers class an OCC ticker an option themselves (`csvfile`, `ofx` through `occ_symbol`), so this is close to a shape no reader makes; if the owner would rather any OCC ticker became a contract, the test goes and 39 becomes `shape:`.
2. `test_only_a_csv_s_unclassed_security_is_classed_by_its_symbol` pins that an OFX file's "other" stays "other" even with a fund-shaped symbol (FXAIX): the code's comment says only a CSV's shape is read. Owner's call if OFX's OTHERINFO should be guessed too (the test would change, and 60 and 64 with it).
3. Notes 36: no walk decision (#838–#842, #755) changes what this lane's earlier tests state, so nothing restated.

## Batch 40

`moolakata/store/repos/ledger.py` `loan_start` (1), `_before_start` (2), `left_out` (4), `left_shown` (4), `_left_key` (1), `left_out_of` (2) and `_keeping` (3), from the fresh runs at 242f5840 (pguerrant 47450032123, job store.n-3, and 48238275503, jobs store.n-3.r1-1..7); the module's code is the same on the branch (`git diff 242f5840 HEAD` empty for `repos/ledger.py`).

Files (new, one per function, notes 42; each imports `_account`, `_apply` and `DAY` from batch 39's `test_repos_ledger_apply_import.py`, and `_terms` from the first): `web/server/tests/test_repos_ledger_loan_start.py` (a checking account carrying a loan's terms by hand has no start and its early row is added; the mortgage beside it starts on its day), `test_repos_ledger_before_start.py` (rows of exactly $1 in and $1 out before the start: a payment and a draw, the whole reason), `test_repos_ledger_left_out.py` (a row left out kept whole, memo and the file's id included, and added later by `add_left_out` as the file's row with both), `test_repos_ledger_left_shown.py` (the import's answer names the row whole: id, day, kind, exact amount, payee, reason), `test_repos_ledger_left_key.py` (two rows of a CSV without ids told apart by amount: the kept one matched, the other kept), `test_repos_ledger_left_out_of.py` (only the named imports' live rows, in the order kept, with SQLite's `reverse_unordered_selects` on, notes 16a), `test_repos_ledger_keeping.py` (a deleted import's kept rows and a deleted kept row are not matched again, both marked by hand, notes 22; `_keeping` directly leaves out the import it's asked for). No stubs; records by `apply_import` and `add_left_out`, a Loan's terms by hand. The seven files run whole in a few seconds on two workers.

Counts (17): killed 16, standing 0, queued 1, bug 0, still left 0.

Killed (16): `loan_start` 3 (a second guard: no save gives a non-loan account terms, so a hand-made Loan row, notes 22); `_before_start` 10; `left_out` 7, 8, 16, 17; `left_shown` 5, 6, 10, 11 (the "XX…XX" keys differ for every row, so not notes 13b); `_left_key` 1; `left_out_of` 3, 6; `_keeping` 6 (no save deletes an import: second guard, hand-marked, notes 22), 7, 17 (a kept row is deleted only when `add_left_out` adds it, after which the file's row matches the added transaction first: second guard, hand-marked, notes 22).

Also queued beside a kill (notes 3), not counted again:
- `x__keeping__mutmut_7`: remove: as batch 39's `x__apply_import__mutmut_121`: `_apply_import`, `_keeping`'s only caller, passes an import made just now whose rows left out are added only after `kept_out` is counted, so `but` excludes nothing; killed by a direct test of the docstring's rule ("the account's other live imports").

Queued (1):
- `x__before_start__mutmut_9`: equivalent: differs only for a zero amount, which never reaches `_before_start`: `_apply_import` leaves out only rows with `amount != 0` (a 0.00 line stays a $0 transaction, notes 11), and `add_left_out` reads only rows `left_out` kept.

Proof: `dongryphon/MoolaKata:48367982193`: killed 16, survived 1 (the one queued). A scratch-copy trial (unchanged copy passes, a broken copy fails) showed the 16 killed and the 1 queued surviving.

Doubts for the coordinator:
1. Notes 36: no walk decision (#838–#842, #755) changes what this lane's earlier tests state, so nothing restated.

## Batch 45

`moolakata/store/repos/ledger.py` `Ledger.replay` (21) and `load` (4), from the changes that stopped on memory or time, run one per job (pguerrant 48338439780, jobs store.n-1..95); the module's code is the same on the branch (`git diff 242f5840 HEAD` empty for `repos/ledger.py`).

Files: `web/server/tests/test_repos_ledger_replay.py` (new, notes 42: `replay` at a day, through `ledger.load`: the lots as their rows say and the lot a sale picked, a later buy's lot not yet there; a traded account's snapshot counted at no day, a snapshot-only account's counted; a hifo wash sale whose replacement was bought before the loss sale, plain until the sale's day and carrying the $200 and the tacked holding period from that day on, the sale's disposal adjusted; the replacement in another account taking the loss into its basis, not in an IRA; a fund sold at average cost; a pair's carried-in lots); `web/server/tests/test_repos_ledger_load.py` (batch 37's, one test added: a raw ledger has no wash sales and its replacement keeps its bought basis). No stubs; records by hand in the `unscoped` session, wash sales by the real `washes.recompute`. Both files run in about 2 s on two workers, setup included.

Counts (25): killed 17 (local), standing 0, queued 8, bug 0, still left 0.

Killed (local) (17), all under "proof pending: memory" below: `Ledger.replay` 32, 33, 34, 35, 42, 43, 44, 45, 46, 47, 48, 49, 53, 55, 60, 62; `load` 17.

Queued (8):
- `xǁLedgerǁreplay__mutmut_50`: remove: the `or (x.transactionId is None and x.acquiredOn <= day)` clause: `Lot.transactionId` is NOT NULL (every lot is made by one, S2.2, and `lots.replay` refuses one without), so it is never true; the change differs otherwise only by taking in lots of transactions after the day, which `lots.replay` never reads (it reads lots only through the transactions replayed).
- `xǁLedgerǁreplay__mutmut_51`: remove: as 50.
- `xǁLedgerǁreplay__mutmut_52`: remove: as 50 (`<` in the never-true clause).
- `xǁLedgerǁreplay__mutmut_56`: remove: `sale_at.get`'s default `(dt.date.max,)` is never used: `_load` makes `sale_at` from these same washes' sale ids (the FK keeps each sale's row), so every wash's sale is in it; `self.sale_at[w.saleId]` would do.
- `xǁLedgerǁreplay__mutmut_58`: remove: as 56.
- `x_load__mutmut_2`: mark: the default `_depth` sets how many accounts deep a chain of pairs is followed (`_carried_in`'s `depth > 4`), a limit chosen in code (notes 14), as batch 37's `x__carried_in__mutmut_53`.
- `x_load__mutmut_8`: equivalent: the name of the session's read-once store; no other `read_once` kind (prices, positions, points, contracts) or session `info` key is named "XXledgersXX", so the ledgers are kept and found the same.
- `x_load__mutmut_9`: equivalent: as 8 ("LEDGERS").

Proof pending: memory (17; notes 44: these functions need the whole memory, so no normal proof was run; the coordinator proves them with per_job=1):
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_32
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_33
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_34
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_35
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_42
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_43
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_44
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_45
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_46
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_47
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_48
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_49
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_53
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_55
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_60
moolakata.store.repos.ledger.xǁLedgerǁreplay__mutmut_62
moolakata.store.repos.ledger.x_load__mutmut_17

Proof: none run (notes 44). A scratch-copy trial (each change applied to a copy of the module imported ahead of the installed one; the unchanged copy passes, a broken copy fails) showed the 17 killed, each by a failing assertion or the code's own error in the expected test, and the 8 queued surviving.

Doubts for the coordinator:
1. Notes 36: no walk decision (#838–#842, #755) changes what this lane's earlier tests state, so nothing restated.

## Batch 46

`moolakata/store/repos/ledger.py` `_load` (19), `_carried_in` (2), `ensure_categories` (8) and `instrument` (4), from the changes that stopped on memory or time, run one per job (pguerrant 48338439780); the module's code is the same on the branch.

Files (notes 44: `_load` and `instrument` added to batch 37's files): `web/server/tests/test_repos_ledger_load.py` (transactions by day then as made, stored out of order; a ledger's own live picks, holdings, anchors and imports, a deleted one of each and another account's anchor and import left out, anchors by day and imports as made; both with SQLite's `reverse_unordered_selects` off and on, notes 16a; a sale naming average cost in a first-in account averages its fund), `test_repos_ledger_instrument.py` (a deleted instrument not found by its symbol; one found by symbol keeps its CUSIP, or takes the file's when it has none; one named by nothing made as "?"), `test_repos_ledger_ensure_categories.py` (new: none added to a database with all; seven shipped ones deleted by hand, children of kept parents, a parent with its children, a parent alone, one with a tax tag, one of its own kind, are each added with name, kind, tag and parent, counted 7, the rest kept by id; then none). No stubs; records by hand in the `unscoped` session. The three files run in about 2 s on two workers.

Counts (33): killed 28 (local), standing 0, queued 5, bug 0, still left 0.

Killed (local) (28), all under "proof pending: memory" below: `_load` 4, 6, 7, 44, 53, 59, 62, 63, 69, 72, 73, 109, 110, and 103, 106, 153 (these three by batch 45's average-cost test and batch 37's raw carried-in test, written after the per-job run); `ensure_categories` 3, 6, 7, 26, 27, 28, 50, 52; `instrument` 26, 39, 64, and 14 (by batch 37's CUSIP test).

Also queued beside a kill (notes 3), not counted again:
- `x_ensure_categories__mutmut_6`, `_26`, `_27`, `_28`, `_50`, `_52`: remove: the count nothing reads: `runtime.py`, the one caller, and the test fixtures drop it; killed by a direct test of the function's result.

Queued (5):
- `x__load__mutmut_39`: equivalent: `if sale_ids` only saves a query: an empty `IN` matches no pick, so the query returns the `[]` the `else` gives.
- `x__load__mutmut_89`: equivalent: `sale_at` stays as first set only when there are no wash sales, and every reader (`Ledger.replay`, `lots.replay`, `holdingcheck.held_on`, `ui/transactions.lot_choices`) reads it only for a wash sale (`lots.replay` as `sale_at or {}` / `sale_at is None or …`), so None reads as {}.
- `x__load__mutmut_102`: equivalent: `averaged` stays as first set only when neither the account nor any of its transactions is at average cost, and it is read only for a sale whose method is average (`lots._transaction`), which then never happens (a pick makes it specific).
- `x__carried_in__mutmut_2`: equivalent: a transaction other than a transfer in, taken in by `or`, can at most add a `carried_in` entry under its own id, which only `lots.replay` reads, and only for a transfer in; a transfer in without a partner goes under None, which matches no transfer out.
- `x__carried_in__mutmut_8`: mark: the chain depth (`depth > 4`), a limit chosen in code (notes 14), as batch 37's `x__carried_in__mutmut_53`.

Proof pending: memory (28; notes 44):
moolakata.store.repos.ledger.x__load__mutmut_4
moolakata.store.repos.ledger.x__load__mutmut_6
moolakata.store.repos.ledger.x__load__mutmut_7
moolakata.store.repos.ledger.x__load__mutmut_44
moolakata.store.repos.ledger.x__load__mutmut_53
moolakata.store.repos.ledger.x__load__mutmut_59
moolakata.store.repos.ledger.x__load__mutmut_62
moolakata.store.repos.ledger.x__load__mutmut_63
moolakata.store.repos.ledger.x__load__mutmut_69
moolakata.store.repos.ledger.x__load__mutmut_72
moolakata.store.repos.ledger.x__load__mutmut_73
moolakata.store.repos.ledger.x__load__mutmut_103
moolakata.store.repos.ledger.x__load__mutmut_106
moolakata.store.repos.ledger.x__load__mutmut_109
moolakata.store.repos.ledger.x__load__mutmut_110
moolakata.store.repos.ledger.x__load__mutmut_153
moolakata.store.repos.ledger.x_ensure_categories__mutmut_3
moolakata.store.repos.ledger.x_ensure_categories__mutmut_6
moolakata.store.repos.ledger.x_ensure_categories__mutmut_7
moolakata.store.repos.ledger.x_ensure_categories__mutmut_26
moolakata.store.repos.ledger.x_ensure_categories__mutmut_27
moolakata.store.repos.ledger.x_ensure_categories__mutmut_28
moolakata.store.repos.ledger.x_ensure_categories__mutmut_50
moolakata.store.repos.ledger.x_ensure_categories__mutmut_52
moolakata.store.repos.ledger.x_instrument__mutmut_14
moolakata.store.repos.ledger.x_instrument__mutmut_26
moolakata.store.repos.ledger.x_instrument__mutmut_39
moolakata.store.repos.ledger.x_instrument__mutmut_64

Proof: none run (notes 44). A scratch-copy trial (unchanged copy passes, a broken copy fails) with every `test_repos_ledger_*.py` file showed the 28 killed and the 5 queued surviving.

Doubts for the coordinator:
1. `ensure_categories` runs in the `server` fixture, so a change to it that raised would fail every test; none of the eight does (they survived the run), and each is killed by the new test's assertions.
2. Notes 36: no walk decision changes what this lane's earlier tests state, so nothing restated.

## Batch 47

`moolakata/store/repos/ledger.py` `match_transfer` (12) and `latest_activity` (2), from the changes that stopped on memory or time, run one per job (pguerrant 48338439780); the module's code is the same on the branch.

Files (new, one per function, notes 42): `web/server/tests/test_repos_ledger_match_transfer.py` (a $1.00 coming in linked to the $1.00 that went out, both ways; a half already linked not linked again though another would match; the other half four days before matched, a fifth-day one not; the same amount the other way left unlinked when it is a trade, another user's, in a deleted account or deleted itself), `test_repos_ledger_latest_activity.py` (an account's newest live transaction's `updatedAt`, a later deleted one not counted, another account's only when asked about, an account without transactions absent). No stubs; records and the second user by hand in the `unscoped` session. Both files run in about 2 s on two workers.

Counts (14): killed 9 (local), standing 0, queued 5, bug 0, still left 0.

Killed (local) (9), all under "proof pending: memory" below: `match_transfer` 2, 4, 18, 19, 20, 23, 39; `latest_activity` 7, 8.

Queued (5):
- `x_match_transfer__mutmut_30`: equivalent: `.join(Account)` without its condition is joined on the one foreign key from Transaction to Account, `accountId`, the same condition.
- `x_match_transfer__mutmut_21`: equivalent: `transfers.best` takes only `transfers.candidates`, which repeats `o.accountId != t.accountId`, so a row of the same account the query lets through is never matched.
- `x_match_transfer__mutmut_22`: equivalent: as 21 (`candidates` repeats `o.transferId is None`).
- `x_match_transfer__mutmut_24`: equivalent: as 21 (`candidates` repeats `o.amount == -t.amount`).
- `x_match_transfer__mutmut_25`: equivalent: as 21 (`candidates` repeats the window, `abs(days) <= DAYS`, the same bound as `transfers.window`).

Proof pending: memory (9; notes 44):
moolakata.store.repos.ledger.x_match_transfer__mutmut_2
moolakata.store.repos.ledger.x_match_transfer__mutmut_4
moolakata.store.repos.ledger.x_match_transfer__mutmut_18
moolakata.store.repos.ledger.x_match_transfer__mutmut_19
moolakata.store.repos.ledger.x_match_transfer__mutmut_20
moolakata.store.repos.ledger.x_match_transfer__mutmut_23
moolakata.store.repos.ledger.x_match_transfer__mutmut_39
moolakata.store.repos.ledger.x_latest_activity__mutmut_7
moolakata.store.repos.ledger.x_latest_activity__mutmut_8

Proof: none run (notes 44). A scratch-copy trial (unchanged copy passes, a broken copy fails) with every `test_repos_ledger_*.py` file showed the 9 killed and the 5 queued surviving.

Doubts for the coordinator:
1. `match_transfer` 21, 22, 24, 25: the query's filters and `transfers.candidates` state the same conditions, so no row tells either copy apart through `match_transfer`. Notes 22 keeps a second guard and tests it directly with a hand-made row, but here no hand-made row reaches one copy without the other; a direct test would have to watch the query's rows (a spy on `transfers.best`, an internal). I queued them `equivalent:`; if notes 22 is read to cover them, the spy test kills all four.
2. `latest_activity`'s docstring says "its newest import or transaction", but it reads transactions only; the test pins what the code does (an import alone moves nothing). Owner's call whether an import with nothing added should count (S12.2.2's "when it was last updated").
3. Notes 36: no walk decision changes what this lane's earlier tests state, so nothing restated.
