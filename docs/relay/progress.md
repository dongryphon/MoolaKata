# Relay progress: settling mutation survivors, lane 22

Batches 15 to 27 of area ui (docs/relay/batch-N.txt; the area's batches are numbered across lanes 21 and 22): `moolakata/ui/settings.py`, `moolakata/ui/sharing.py`, `moolakata/ui/stream.py`, `moolakata/ui/tags.py`, `moolakata/ui/watchlist.py`; whole functions of about 40 survivors, a function with more a batch of its own, 711 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed), leaving out the stale ui's `ui/dashboard.py` and `ui/conventions.py`. Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 15

Files: `web/server/tests/test_settings_routes.py` (two tests added, `test_a_setting_the_server_keeps_is_refused_at_its_key` and `test_a_save_answers_a_setting_as_it_now_stands`; the unknown-id 404 in `test_a_setting_is_saved_once_by_its_key_and_keeps_it` now pins its words). Merged current MojoKata main (with #802) first, per note 17.

Counts: killed 13, standing 0, queued 6, bug 0, still left 0 (19).

Queued:
- `x__setting_create__mutmut_44`: equivalent: the new row's `updatedById=None` is always overwritten by `_setting_apply` (a password always sets it; any other key sets it since `new` is true); the constructor's `updatedById` could be removed.
- `x__setting_create__mutmut_48`: equivalent: as 44, `updatedById` left out of the constructor and set by `_setting_apply`.
- `x__setting_create__mutmut_49`: equivalent: only a password's row keeps this starting value, and nothing reads it (`_setting_current` answers null for a password without reading it; `settings.get` and `settings.section` read only defined keys, and passwords aren't defined there).
- `x__setting_create__mutmut_50`: equivalent: as 49, "NULL" in a password's row value is never read.
- `x__setting_current__mutmut_5`: equivalent: a password's row value is always JSON "null" (only `_setting_create` writes one), so `json.loads` gives the same None.
- `x__setting_update__mutmut_18`: equivalent: `new=None` is read only by `or new` in `_setting_apply`, where None and False are both false.

Proof: dongryphon/MoolaKata:47449323277, killed 13, survived 6 (the 6 queued above). A scratch-copy trial beforehand gave the same split.

Doubts: 49/50 and 5 could instead be killed by pinning a password row's stored value as JSON null, but no requirement or schema.md line states that shape, so I queued them as equivalent and didn't pin storage.

Ruling (coordinator, after the batch): a password setting's row holds no value, its value column JSON null, because S14.4 keeps every secret encrypted on its own, apart from the record, so a settings row never carries a copy of the password, not even a placeholder. Pinned by `test_a_password_settings_row_holds_no_copy_of_it` in `web/server/tests/test_settings_routes.py`: a saved password's row value is `"null"` and the password appears in none of the row's fields; and (note 22, the second guard tested with a hand-made row) a password record answers null even from a row holding text. A scratch-copy trial killed all three: `x__setting_create__mutmut_49`, `x__setting_create__mutmut_50` and `x__setting_current__mutmut_5` are now killed (their names added to `batch-16.names`, so batch 16's proof covers them). 44, 48 and `x__setting_update__mutmut_18` stay queued `equivalent:` as above.

New counts: killed 16, standing 0, queued 3, bug 0, still left 0 (19).

## Batch 16

Files: `web/server/tests/test_settings_routes.py` (six tests added: `test_a_password_of_500_characters_is_kept`, `test_a_setting_records_who_saved_it`, `test_the_stub_bitcoin_source_is_only_for_dev_modes_stubs`, `test_a_network_setting_needs_the_password_again`, `test_sign_up_without_email_is_refused_at_the_record_that_turned_it_on`, `test_reading_jobs_changed_while_reading_is_off_resize_the_reader_and_queue_nothing`). `settings.py` is the same at 849031dd and MojoKata main (note 25: nothing stale). The receipt reader, a worker process, is a stand-in (`server.reader`, note 6) in the reading test; everything else goes through the save.

Counts: killed 16, standing 0, queued 14, bug 0, still left 0 (30).

Queued:
- `x__setting_apply__mutmut_121`: equivalent: `sort_keys` only orders an object's keys, and no setting's value is an object (every definition coerces to a scalar or a list of text).
- `x__setting_apply__mutmut_123`: equivalent: as 121, `sort_keys` left out.
- `x__setting_apply__mutmut_124`: equivalent: as 121, `sort_keys=False`.
- `x__setting_apply__mutmut_129`: equivalent: the `ctx.verify` key only runs the reading check once per save; no other check uses the name, so any other key (None included) runs the same.
- `x__setting_apply__mutmut_133`: equivalent: as 129, "XXreadingXX".
- `x__setting_apply__mutmut_134`: equivalent: as 129, "READING".
- `x__setting_apply__mutmut_137`: equivalent: as 129, the "settings" check's key None.
- `x__setting_apply__mutmut_141`: equivalent: as 137, "XXsettingsXX".
- `x__setting_apply__mutmut_142`: equivalent: as 137, "SETTINGS".
- `x__reading_after__mutmut_16`: equivalent: unread text, the `as_server` reason.
- `x__reading_after__mutmut_17`: equivalent: unread text, as 16.
- `x__reading_after__mutmut_22`: equivalent: the `ctx.after` key only runs the reader's work once per save; no other after-work uses the name, so None runs the same.
- `x__reading_after__mutmut_26`: equivalent: as 22, "XXreadingXX".
- `x__reading_after__mutmut_27`: equivalent: as 22, "READING".

Proof: dongryphon/MoolaKata:47456184412, killed 19, survived 14: the 16 counted killed here, batch 15's ruling's three (`x__setting_create__mutmut_49`, `_50`, `x__setting_current__mutmut_5`, added to `batch-16.names`), and the 14 queued above surviving. A scratch-copy trial beforehand gave the same split.

Doubts: `test_a_setting_records_who_saved_it` pins `updatedById` as a who-column (note 13a); 58 is the only change it was needed for. The verify/after key changes (129–142, 22–27) could instead be `mark:` if the owner prefers marking dedup names as no-mutate; I queued them `equivalent:` since no output can differ.

## Batch 17

Files: `web/server/tests/test_settings_routes.py` (three tests added: `test_sign_in_over_none_is_refused_at_the_record_that_chose_none`, `test_a_settings_change_is_recorded_for_admins_with_every_field_it_changed`, `test_the_hosts_the_server_may_reach_follow_a_saved_host_or_bitcoin_setting`). `settings.py` is the same at 849031dd and MojoKata main (note 25: nothing stale). Batch 16's `test_sign_up_without_email_is_refused_at_the_record_that_turned_it_on` already kills the sign-up refusal's field error changes (37–51). Everything goes through the save; nothing stubbed.

Counts: killed 27, standing 0, queued 11, bug 0, still left 0 (38).

Queued:
- `x__settings_after__mutmut_55`: equivalent: the save reads only a check's field errors and status (`save.py` turns them into its own `save-refused`, "Nothing was saved."), so the sign-up problem's own code is never read; `_settings_after` is reached only through the save's verify.
- `x__settings_after__mutmut_56`: equivalent: unread text, as 55, the sign-up problem's own words.
- `x__settings_after__mutmut_63`: equivalent: as 55, "XXsignup-needs-emailXX".
- `x__settings_after__mutmut_64`: equivalent: as 55, "SIGNUP-NEEDS-EMAIL".
- `x__sign_in_needs_tls__mutmut_60`: equivalent: as 55, the sign-in problem's own code (`_sign_in_needs_tls` is called only from `_settings_after`).
- `x__sign_in_needs_tls__mutmut_61`: equivalent: unread text, as 60, the sign-in problem's own words.
- `x__sign_in_needs_tls__mutmut_68`: equivalent: as 60, "XXsign-in-needs-tlsXX".
- `x__sign_in_needs_tls__mutmut_69`: equivalent: as 60, "SIGN-IN-NEEDS-TLS".
- `x__settings_after__mutmut_115`: equivalent: the `ctx.after` key only runs `apply_egress` once per save (prices and wallets ask with the same "egress"); with another key it runs twice, rebuilding the same allowed hosts, so no output differs.
- `x__settings_after__mutmut_119`: equivalent: as 115, "XXegressXX".
- `x__settings_after__mutmut_120`: equivalent: as 115, "EGRESS".

Proof: dongryphon/MoolaKata:47461246198, killed 27, survived 11 (the 11 queued above). A scratch-copy trial beforehand gave the same split.

Doubts: the eight problem code/words changes (55–64, 60–69) could instead be killed by a direct test of the convention `refuse_all` states ("the problem's own code and words are the first refusal's, for a caller that reads them"), or the two raises could become `refuse_all([error])`; I queued them since no caller reads them. The egress test asserts only what a save must add (the SMTP host; the explorer once a wallet exists), never that an unrelated save leaves the guard alone, as a real guard always matches Settings.

## Batch 18

Files: `web/server/tests/test_settings_routes.py` (three tests added: `test_a_setting_put_back_to_its_default_records_who_did`, `test_email_shows_the_mail_tasks_last_run_and_a_password_set_by_no_one_named`, `test_bitcoin_shows_its_tasks_last_run_the_live_wallets_and_both_certificates`; `remove` now imported at the top from `edits`). `settings.py` is the same at 849031dd and MojoKata main (note 25: nothing stale). The task runs (`TaskRun` rows for "mail" and "bitcoin"), the unnamed password (`secrets.put` with no setter) and the two certificate settings (`settings.put`, as the bitcoin sync and trust route write them) are hand-made rows; the wallets go through the save. Nothing stubbed.

Counts: killed 22, standing 0, queued 6, bug 0, still left 0 (28).

Queued:
- `x__setting_delete__mutmut_4`: equivalent: the `ctx.verify` key only runs the reading check once per save (as batch 16's 129–142); with None, a save that also changes another reading setting runs `_reading_after` twice, and its `ctx.after("reading")` keeps the first one's work, so no output differs.
- `x__setting_delete__mutmut_8`: equivalent: as 4, "XXreadingXX".
- `x__setting_delete__mutmut_9`: equivalent: as 4, "READING".
- `x__setting_read__mutmut_11`: equivalent: `_setting_current` never reads its `ctx`; the parameter is `save.Kind`'s `current` signature, so it can't be removed.
- `x__bitcoin_view__mutmut_55`: equivalent: unread text, the wallet count's `unscoped` reason.
- `x__bitcoin_view__mutmut_56`: equivalent: unread text, as 55.

Proof: dongryphon/MoolaKata:47466276472, killed 22, survived 6 (the 6 queued above). A scratch-copy trial beforehand gave the same split.

Doubts: the wallet count's test needs two other accounts (checking and savings) beside one live and one deleted wallet, since with only one other account the `!=` change counts the same 1 (why 51 survived `test_retention.py`'s check). The unnamed password (no setter recorded) is a hand-made secret row; I found no path today that stores one without a setter, but `SecretSet.setBy` is nullable for it and the view must answer it, not fail.

## Batch 19

Files: `web/server/tests/test_settings_routes.py` (one test added, `test_the_reading_queue_counts_every_users_live_receipts_by_state_and_the_last_read`). `settings.py` is the same at 849031dd and MojoKata main 242f5840 (note 25: nothing stale). The receipts are uploaded by a user (not the admin) through the API; their reading states, read moments and deletions are set by hand in a tx, as the reader (a worker process) writes them. Nothing stubbed.

Counts: killed 25, standing 0, queued 11, bug 0, still left 0 (36).

Queued:
- `x__queue__mutmut_15`: equivalent: unread text, the queue count's `unscoped` reason.
- `x__queue__mutmut_16`: equivalent: unread text, as 15.
- `x__queue__mutmut_25`: equivalent: unread text, the last run's `unscoped` reason.
- `x__queue__mutmut_26`: equivalent: unread text, as 25.
- `x__queue__mutmut_65`: remove: `isinstance(last, str)` is never true: `func.max(Receipt.readAt)` keeps the column's `UtcTimestamp` type, so the value comes back an aware datetime (or None); the `fromisoformat(...).replace(tzinfo=UTC)` branch can go, leaving `lastRun=last`.
- `x__queue__mutmut_67`: remove: as 65, the unreached branch's `tzinfo`.
- `x__queue__mutmut_68`: remove: as 65, the unreached branch's `fromisoformat(None)`.
- `x__database_bytes__mutmut_6`: equivalent: SQLite reads a PRAGMA's keyword and name in any case (note 18: the library ignores the change), "pragma page_count".
- `x__database_bytes__mutmut_7`: equivalent: as 6, "PRAGMA PAGE_COUNT".
- `x__database_bytes__mutmut_13`: equivalent: as 6, "pragma page_size".
- `x__database_bytes__mutmut_14`: equivalent: as 6, "PRAGMA PAGE_SIZE".

Proof: dongryphon/MoolaKata:47470780947, killed 25, survived 11 (the 11 queued above). A scratch-copy trial beforehand gave the same split.

Doubts: the `None` reason changes (5, 20) are killed, not unread text: `unscoped(…, None)` leaves the statement scoped to the admin's session, so the counts miss another user's receipts; the test's receipts are jane's for that. The reader's last run is the latest `readAt` over every receipt, deleted ones included (the code doesn't filter it); the test keeps the latest on a live receipt so it pins neither way.

## Batch 20

Files: `web/server/tests/test_settings_routes.py` (one test added, `test_key_storage_shows_every_part_of_the_restore_schedule_and_re_encryption_files`; and, for batch 19's doubt 2 as the coordinator ruled, `test_the_reading_queue_counts_every_users_live_receipts_by_state_and_the_last_read` now deletes the receipt read last and asserts the reader's last run stays its read moment). `settings.py` is the same at 849031dd and MojoKata main 242f5840 (note 25: nothing stale). The restore report, the scheduled journal and the last run's report are the real files in the data directory: the restore report through `maintenance.write_restore_report` and the journal through `reencrypt.schedule`, as the unlock and Settings write them, and the run's report written by hand in the shape `reencrypt.run` writes. Nothing stubbed.

Counts: killed 35, standing 0, queued 0, bug 0, still left 0 (35).

Proof: dongryphon/MoolaKata:47474460965, killed 35. A scratch-copy trial beforehand gave the same.

Doubts: none. The earlier `test_key_storage_shows_a_restore_a_scheduled_and_a_last_re_encryption` stubs the three file readers; the new test goes through the files and now covers all it pins but the started journal and the restore without a moment, so it is left as it is.

## Batch 21

Files: `web/server/tests/test_settings_routes.py` (two tests added: `test_each_copy_is_re_encrypted_unless_chosen_otherwise_and_another_choice_is_refused`, `test_key_storage_lists_each_copy_with_what_it_is_its_size_and_the_key_it_opens_with`). `settings.py` is the same at 849031dd and MojoKata main 242f5840 (note 25: nothing stale). The copies are real: two backups through `maintenance.backup`, and a before-restore folder with no keyring made by hand, as a restore sets one aside. Nothing stubbed.

Counts: killed 32, standing 0, queued 0, bug 0, still left 0 (32).

Proof: dongryphon/MoolaKata:47477944030, killed 32. A scratch-copy trial beforehand gave the same.

Doubts: `_copies_choices`'s docstring says "a choice for no copy refused", but a choice naming no copy on the host is dropped, not refused (only a choice that isn't reencrypt, delete or leave is). No survivor here turns on it, so nothing is pinned either way; if R3.11 (#755) reads it as a field the save doesn't have, it wants a refusal at `copies` and an xfail test in a later batch.

## Batch 22

Files: `web/server/tests/test_sharing.py` (helper `_link_with` and two tests added: `test_the_share_dialog_lists_the_active_people_and_groups_by_name_each_with_its_grant`, `test_share_these_accounts_too_gives_a_group_what_each_member_cant_see`), `web/server/tests/test_settings_routes.py` (one test added, `test_copies_kept_takes_the_phrase_only_below_both_the_days_kept_now_and_the_backups_there`). `settings.py` and `sharing.py` are the same at 849031dd and MojoKata main 242f5840 (note 25: nothing stale). In the dialog's test, the item's owner is an admin, who reads inactive users and groups (the access views' admin parts), so only the dialog's own `active` filters leave them out. The linked servers and their people, and one user's avatar and another's deactivation, are hand-made rows (as a link's pull and Profile write them). Groups and shares go through the save, and the backups through `maintenance.backup`. Nothing is stubbed. The `_share_too` test is a direct test of the helper (note 2).

Counts: killed 31, standing 4, queued 5, bug 0, still left 0 (40).

Standing:
- `x_view__mutmut_40`: standing: filter. `Group.deleted == false()`: the Group access view hides deleted groups from every reader, admins included (`NOT g."effectiveDeleted"` in both parts).
- `x_view__mutmut_61`: standing: filter. `User.deleted == false()`: the User access view hides deleted users from everyone (`AccessUser` is live users only, and the admins' part is `NOT x."effectiveDeleted"`).
- `x__linked__mutmut_7`: standing: filter. `Link.deleted == false()`: the Link access view (`_admins_and_readers`) hides deleted links from every reader.
- `x__linked__mutmut_23`: standing: filter. The same as 61, for a linked server's people.

Queued:
- `x__share_too__mutmut_23`: equivalent: `through[uid] = set(got)` in place of `|=`. Every group adds all of each of its members' hidden accounts to `got`, so after any group a member is in, `through[uid]` holds all of `hidden[uid]` either way, and `own` is empty. `through` could be just the set of people in a group that holds the portfolio.
- `x__owner_only__mutmut_6`: remove: `access.need` reads its `what` only for `writable` and other permissions. A `shareable` refusal's words are fixed ("Only the owner changes who this is shared with."), so `kind.replace("-", " ")` is never read and can go.
- `x__owner_only__mutmut_12`: remove: as 6, `what` left out.
- `x__owner_only__mutmut_20`: remove: as 6, "XX-XX".
- `x__owner_only__mutmut_21`: remove: as 6, "XX XX".

Proof: dongryphon/MoolaKata:47482454041, killed 31, survived 9 (the 4 standing and 5 queued above). A scratch-copy trial beforehand gave the same split (unchanged copy passes, a broken copy fails).

Doubts:
1. `x_view__mutmut_30` is killed by a local user's grant saved with Include receipts on: the save keeps `includeReceipts` for any user grant (`and bool(body.userId)`), and the dialog shows it as saved. Include receipts only means something for a linked server's person (S11.5.1). If R3.11 (#755) reads it as a field a local user's grant doesn't have, the save should refuse it at `includeReceipts`. That would want an xfail test, and the dialog test's John would lose it (30 would then be `remove:`, since no local grant could hold it).
2. The dialog test expects the built-in Admins group first, as one of the groups listed (`("Admins", "none", 1, None)`). That is how the code lists it today. If Admins shouldn't be offered as a grantee, that's a requirement question.

## Batch 23

Files: `web/server/tests/test_sharing.py`. Tests added: `test_a_shares_kind_is_told_once_the_save_commits_to_each_user_it_reaches` (with helper `_share_op`), `test_a_share_with_a_group_is_in_activity_naming_the_group`, `test_a_share_someone_else_gave_stays_in_the_owners_activity_once_the_item_is_deleted`. `test_inactive_users_cant_be_added` now pins the refusal's field and words. Note 33's two decisions are applied: `test_the_share_dialog_offers_no_admins_group` (xfail, #840) and `test_include_receipts_on_a_share_to_a_local_user_or_a_group_is_refused_at_it` (xfail, #755, refused at `includeReceipts` when made for a user or a group, and when changed). Batch 22's dialog test no longer gives John Include receipts. It now leaves the Admins row out of its comparison, and the new xfail test checks that row's absence. `sharing.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25: nothing stale). The live stream's `server.events.publish` is replaced by a stand-in that records each call (note 6: what leaves the server for the browser, as `test_import_routes.py` does). The save's own `saved` event is left out of what the test compares. Everything else goes through the save and the API: the groups, the member who left, the person (made by Jane, shared by the admin, deleted by Jane).

Counts: killed 32, standing 0, queued 8, bug 0, still left 0 (40).

Queued:
- `x__grantee__mutmut_36`: equivalent: unread text, the user lookup's `unscoped` reason.
- `x__grantee__mutmut_37`: equivalent: unread text, as 36.
- `x__grantee__mutmut_123`: equivalent: unread text, the group lookup's `unscoped` reason.
- `x__grantee__mutmut_124`: equivalent: unread text, as 123.
- `x__told__mutmut_6`: equivalent: `"share-told"` is a key in `ctx.notes` that only `_told` uses, so None works the same.
- `x__told__mutmut_10`: equivalent: as 6, "XXshare-toldXX".
- `x__told__mutmut_11`: equivalent: as 6, "SHARE-TOLD".
- `x__given__mutmut_37`: equivalent: a removal's entry gains `"allow": null` in its detail, and nothing reads it. The words for `share.removed` name no level, and Activity's access view reads only `granteeId`. A grant that is given or changed always has an allow.

Batch 22, changed by note 33(b): `x_view__mutmut_30` moves from killed to queued, as `remove:`. Once a local user's grant can't hold Include receipts (#755), view's `includeReceipts` for a local user is always false, so that part of `grant()` can go. A scratch-copy trial of batch 22's 30 sharing.py changes against the edited tests left the other 20 kills intact. Batch 22's counts are now killed 30, standing 4, queued 6 (40).

Proof: dongryphon/MoolaKata:48240839589, killed 32, survived 8 (the 8 queued above). A scratch-copy trial beforehand gave the same split (the unchanged copy passes, a broken copy fails).

Doubts:
1. The dialog test leaves out the Admins row instead of becoming the strict xfail note 33(a) names. Making the whole test xfail would have lost its kills from batch 22: under a strict xfail a mutant that also fails still passes. So the Admins rule has its own small xfail test, and once #840 is fixed the filter in the dialog test can go.
2. The #755 xfail test pins only the status (422) and the field (`includeReceipts`), not a code or words, since the refusal's code isn't decided. Lane 14 used `not-of-kind` with words for each kind of record.
3. The scratch folder of this session is shared with other lanes' agents. My first trial's copy was overwritten mid-run by another agent's `trial.py`, and that run is discarded. The trial that counts ran in a lane-specific folder.

## Batch 24

Files: `web/server/tests/test_sharing.py`. `sharing.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25: nothing stale).

Why 327 survived: `_share_kind` runs only at import, in the module's loop over the shareable kinds. It builds each kind's record models and the save functions (`create`, `editable`, `current`, `update`, `delete`, `read`) as closures, and mutmut's workers fork after that import. So no test ever ran a changed `_share_kind`. I didn't mark it as import-time code: it's a plain function a test can call (as lane 19 did for the settings factories). An autouse fixture, `_share_kinds_built_here`, builds every share kind again in each test of the file and puts it in the save's `KINDS` in place of the import's. `monkeypatch.setitem` puts the import's kinds back after the test. With that fixture, every test in the file saves through kinds whose code a run can change. The fixture alone killed 278 (first proof).

Tests added for what was left:
- `test_more_sent_to_a_linked_server_needs_the_password_again`: S13.7.2. Sessions are aged by `conftest.stale`, a hand-made `authAt`.
- `test_a_linked_persons_grant_keeps_include_receipts_as_saved`
- `test_a_grant_changed_or_taken_away_is_told_to_whoever_it_reached`: `server.events.publish` is replaced by a stand-in that records each call, as in batch 23.
- `test_a_grant_given_changed_and_taken_away_is_each_in_activity`
- `test_a_grant_records_who_made_it_and_who_took_it_away`: the who-columns, note 13a.
- `test_each_share_kinds_record_is_in_the_contract_with_its_items_prefix`: calls `contract._saved` directly (note 2). S17.3.9.2: each kind's `<Table>Record` name, `x-entity`, its item's `x-prefix` and the description.
- `test_taking_a_share_away_drops_only_the_tags_of_whoever_no_longer_reaches_it`

`test_a_grant_names_one_active_user_or_group_once` now also refuses a user granted twice (at `userId`). It pins the 404's code and words for a removed grant and for one never made.

From batch 23's ruling 2, the #755 xfail test now asserts the code `not-of-kind`. Note 36: no other test this lane wrote states behaviour #838–#842 or #755 changes. The dialog test was restated in batch 23.

Counts: killed 319, standing 0, queued 8, bug 0, still left 0 (327).

Queued:
- `x__share_kind__mutmut_77`: remove: `_reaches` never reads its `receipts` parameter, so `create`'s `body.includeReceipts` there can go. Whether the password is asked again turns only on the grantee being a linked server's user. `update` calls it only when Include receipts is turned on.
- `x__share_kind__mutmut_203`: remove: as 77, `update`'s `True` (None).
- `x__share_kind__mutmut_207`: remove: as 203, False.
- `x__share_kind__mutmut_112`: remove: `_told` never reads its `item_id` parameter (who is told turns on the kind and the grantee), so `create`'s `body.targetId` there can go.
- `x__share_kind__mutmut_228`: remove: as 112, `update`'s `row.targetId`.
- `x__share_kind__mutmut_284`: remove: as 112, `delete`'s `row.targetId`.
- `x__share_kind__mutmut_161`: equivalent: `current` never reads its `ctx`. The parameter is `save.Kind`'s `current` signature, so it can't be removed (as batch 18's `x__setting_read__mutmut_11`). Here it is `update`'s `current(None, row)`.
- `x__share_kind__mutmut_321`: equivalent: as 161, `read`'s `current(None, ...)`.

Proofs: dongryphon/MoolaKata:48249284834 (all 327 names, with the fixture only): killed 278, survived 42, no tests 7. dongryphon/MoolaKata:48253943500 (those 49, with the tests above): killed 41, survived 8 (the 8 queued above). Before the second proof, a scratch-copy trial of the riskiest ones (7, 11, 15, 16, 20, 24, 88, 95, 199, 200, 247) killed them all.

Doubts:
1. The fixture is autouse for the whole of `test_sharing.py`. It costs about a millisecond a test, but it means every test there runs a kind built in the test, not the one the app uses. The kinds are the same code, built the same way. If the owner would rather keep `_share_kind`'s inner functions out of a closure, they could move to module level, taking `kind` and `entity`. Then no fixture is needed, and nothing is lost to import.
2. `x__share_kind__mutmut_199` is killed only because a save sending a linked grant's Include receipts off, unchanged, still runs `update` (and, under the change, asks for the password again). The dialog never sends an unchanged grant, so that test step is a save the UI doesn't make. The rule it states ("only turning Include receipts on asks again") is the code's own comment's.

## Batch 25

Files: `web/server/tests/test_sharing.py` (two tests added, `test_each_receiver_sets_count_in_my_totals_once_for_each_account_shared_with_them` and `test_count_in_my_totals_is_its_receivers_own_even_read_as_the_server`; `test_count_in_my_totals_and_all_my_accounts` now pins the owner-counts refusal's words, and `test_count_in_my_totals_is_set_once_per_account_and_stays_with_it` the 404's code and words), `web/server/tests/test_tag_uses.py` (three tests added: `test_a_receipt_carrying_a_tag_counts_and_a_new_tag_counts_none`, `test_a_rename_is_in_activity_by_who_made_it_and_a_delete_records_who_did_it`, `test_only_its_owner_changes_a_live_tag_even_read_as_the_server`), `web/server/tests/test_watchlist.py` (one test added, `test_a_change_is_a_percentage_of_its_base_and_none_from_a_base_of_nothing`, a direct test of `_change`, note 2), and a new `web/server/tests/test_stream_ends.py` (two tests: the stream's deadline and its unsubscribe, the keepalive and what follows it; `test_core.py` holds the other stream tests but is shared, note 15). `sharing.py`, `stream.py`, `tags.py` and `watchlist.py` are the same at 849031dd and MojoKata main 45edfe7c (note 25: nothing stale).

The two "read as the server" tests are the standing access-check kind tested with an unscoped session (`db.tx(unscoped="test")`, a `save.Ctx` built as `test_import_routes.py` builds one): the per-user views already give a scoped session only its user's live rows, so `counted_for`'s user filter, `_counted_create`'s `by_key` user and both `editable`s' owner and deleted checks differ only there. Their records are made through the save first. The deadline test replaces `stream.time` with a stand-in clock that stands still (a clock, an outside boundary, note 6), so the deadline falls exactly on the stream's start; it takes at most four chunks, so the `<` change's endless keepalives fail it at once (note 12). The keepalive test's `session_ended` stand-in publishes an event on its first call and ends the session on its second. Nothing else is stubbed.

Counts: killed 31, standing 0, queued 9, bug 0, still left 0 (40).

Queued:
- `x_stream__mutmut_18`: equivalent: `break` to `return` at the deadline; nothing follows the loop but the `finally`, which runs either way.
- `x_stream__mutmut_37`: equivalent: as 18, after the session's end at a keepalive.
- `x_stream__mutmut_44`: equivalent: as 18, on "closing".
- `x_stream__mutmut_48`: equivalent: as 18, after a session event.
- `x_stream__mutmut_39`: equivalent: unread text, the keepalive comment's words (`: KEEPALIVE`); EventSource skips a comment line. The test pins it as a comment (a colon, one line, the blank line), which kills 38's `XX` around it.
- `x_uses__mutmut_6`: equivalent: `.join(table, None)`; SQLAlchemy infers the same `ON` from the pair table's one foreign key to the record table (the compiled statement is identical for all three carriers; note 18).
- `x_uses__mutmut_8`: equivalent: as 6, the `ON` left out.
- `x__update__mutmut_31`: equivalent: the rename's Activity `owner=None`. Only a tag's owner renames it (`_editable`), so its actor is always its owner, and the Activity view reads either (`userId IN (actorId, ownerId)`); nothing else reads `ownerId`. The `owner=` could go.
- `x__update__mutmut_35`: equivalent: as 31, `owner` left out.

Proof: dongryphon/MoolaKata:48260237784, killed 31, survived 9 (the 9 queued above). A scratch-copy trial beforehand gave the same split (the unchanged copy passes; the copy imported, as its kills show).

Doubts:
1. `x_uses__mutmut_27` (`q.where(None)` for receipts) is killed, not standing: SQLAlchemy renders `where(None)` as `WHERE NULL`, so no receipt counts at all. The `deleted == false()` it replaces is a filter the Receipt view also applies (a deleted receipt has no rows there), so a change dropping only the filter would be `standing: filter`.
2. A tag's save answer always says `uses: 0` (`read` calls `tag_out` without uses), also for a renamed tag that records carry: `test_a_rename_…` saves a rename of a tag on a transaction and a rule and the answer says 0. The tag box reads uses from `/ui/api/tags`, so nothing shows it today; the test pins only a new tag's 0, which is true. If the save's answer should be right for a rename too, it's a bug for the owner (not filed, nothing pinned).
3. `_change`'s base of 0: the quote sources refuse a price of 0 or less (coinbase, cboe), so a 0 close reaches `_change` only from another price's path (a typed or imported price, if one may be 0). The direct test pins the rule (no change from a base of nothing, rather than a division by it); if no 0 close can be stored, `<= 0` could be `is None`-only (`shape:`).

## Batch 26

Files: `web/server/tests/test_watchlist.py` (six tests added: `test_a_quote_without_a_close_shows_its_source_by_name_and_no_change`, `test_two_closes_give_a_days_change`, `test_a_coins_quote_is_dated_and_aged_by_utc_and_its_close_by_calendar_days`, `test_a_closes_source_is_its_live_close_of_that_day_whatever_the_row_order`, `test_a_watchlist_is_its_users_live_entries_in_the_order_added_even_read_as_the_server`, `test_a_symbol_is_taken_only_by_its_adders_own_live_entry_even_read_as_the_server`, with the helper `_read_both_ways`; `test_a_quote_on_the_day_of_the_last_close_gives_way_to_it` now also pins that nothing of the quote shows), `web/server/tests/test_tag_uses.py` (batch 25's ruling 2: `test_a_renamed_tags_save_answer_counts_what_carries_it`, `xfail(strict=True)` citing #850; not one of this batch's survivors). `watchlist.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25: nothing stale). Batch 25's ruling 3: `_change`'s `<= 0` stays as a second guard (note 22), its kills as they are; nothing changed for it.

The closes, quotes and instruments are hand-made rows (`Price`, `Quote`, `repo.instrument`), as the price refresh writes them; the entries go through the save, except in the two "read as the server" tests and the row-order test, which call `rows` and `_create` with an unscoped session (the standing access-check kind tested unscoped, as batch 25) on hand-made `WatchedInstrument` rows (chosen `createdAt` and ids, one removed, one another user's). `_create`'s `ctx.request` is a stand-in holding only the server, for the after-work it registers. The row-order tests read in both `reverse_unordered_selects` states (note 16a). The coin test fixes the clock at a Saturday noon in New York.

Counts: killed 22, standing 0, queued 11, bug 0, still left 0 (33).

Queued:
- `x_rows__mutmut_5`: equivalent: `order_by(createdAt, None)`. Entries added at one instant come out in id order anyway: SQLite gives the tied rows in id order in both `reverse_unordered_selects` states, even with the later id stored first and on the earlier instrument (tried in a scratch copy). The test pins the order the code states (#778); the change can't show here.
- `x_rows__mutmut_7`: equivalent: as 5, the id tie-break left out.
- `x_rows__mutmut_37`: mark: the 10 days the close history reaches back before a year ago to find the close a year back is a window chosen in code (S4.3 and S12.2.12 name only "a year back"), so a tuning value (note 14).
- `x_rows__mutmut_191`: equivalent: `dayChange`'s `if price is not None`. Price and base are set together, so with no price the base is None too and `_change` answers None either way.
- `x_rows__mutmut_198`: equivalent: as 191, `yearChange`: with no price there are no closes, so nothing a year back either.
- `x__create__mutmut_92`: equivalent: the `ctx.after` key only runs the prices refresh once per save (as batch 16's 129–142); no other after-work uses it, so None runs the same.
- `x__create__mutmut_96`: equivalent: as 92, "XXwatchlist.pricesXX".
- `x__create__mutmut_97`: equivalent: as 92, "WATCHLIST.PRICES".
- `x__create__mutmut_102`: equivalent: as 92, the quotes run's key None.
- `x__create__mutmut_106`: equivalent: as 102, "XXwatchlist.quotesXX".
- `x__create__mutmut_107`: equivalent: as 102, "WATCHLIST.QUOTES".

Proof: dongryphon/MoolaKata:48271434206, killed 22, survived 11 (the 11 queued above). A scratch-copy trial beforehand gave the same split (the unchanged copy passes, a deliberately broken one fails).

Doubts:
1. The first trial ran an unchanged copy that failed: two entries added at the fixed clock's one instant are listed in id order, which is random between them. Two tests now sort what they compare; the trial was run again from scratch.
2. 191 and 198 can't be tested apart from their callers (the guard is inside `rows`), so note 22's hand-made row doesn't reach them; I queued them `equivalent:`. If the owner prefers, they could be `remove:` (the guards restate `_change`'s own `base is None`).

## Batch 27

Files: `web/server/tests/test_watchlist.py`. One test added, `test_only_its_adders_live_entry_is_theirs_to_remove_even_read_as_the_server` (calls `_editable` with an unscoped session on entries made through the save: Jane's own live one is hers; the admin's and her own removed one are each a 404 with its code and words). `test_a_watchlist_is_its_users_alone` now pins the 404's code and words through the save (with the helper `not_found`), for another user's entry and for one never made. `test_an_entry_is_never_changed` now pins the refusal's field (none), code and words. `watchlist.py` is the same at 849031dd and MojoKata main 45edfe7c (note 25: nothing stale). Nothing is stubbed.

`x__editable__mutmut_6` (`or` to `and`) is the standing access-check kind tested unscoped: the per-user view already gives a scoped session only its user's live entries, so the change shows only there, and is killed.

Counts: killed 13, standing 0, queued 0, bug 0, still left 0 (13).

Proof: dongryphon/MoolaKata:48278316973, killed 13. A scratch-copy trial beforehand killed all 13 (the unchanged copy passes, a deliberately broken one fails).

Doubts: none.
