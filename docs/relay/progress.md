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
