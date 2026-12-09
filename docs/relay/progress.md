# Relay progress: settling mutation survivors, lane 20

Batches 35 to 50 of area links (docs/relay/batch-N.txt; the area's batches are numbered across lanes 18 to 20): `moolakata/links/serve.py`, `moolakata/links/signing.py`, `moolakata/ui/linked.py`, `moolakata/ui/links.py`; whole functions of about 40 survivors, a function with more a batch of its own, 491 survivors in all, from the H1.29 rest round's records (its rest worktree at 8dc18718, not yet committed) (no module of the area is stale). Branched from main 849031dd, where these modules' code is the same. Lanes 14 to 23 run side by side, each writing tests only for its own modules (coordinator's notes, item 15). One agent at a time; the coordinator checks each batch before the next starts. Proofs on dongryphon/MoolaKata.

## Batch 35

`serve.shared_items` (26). Merged current MojoKata main (242f5840, with #802) first (notes 17).

Files: `web/server/tests/test_link_serve.py` (new; no file of this module's existed, notes 15).

Counts (26): killed 16, standing 0, queued 10, bug 0, still left 0.

Killed: by `test_a_link_is_sent_what_its_live_people_may_read_each_named_and_owned_as_shown`
(the whole result for one link: an account read by two of its people, a local reader beside them,
items of the other link's, a removed and an inactive remote user's, a giving plan, a gift plan
for a person here and one for that server's own person, an ownerless person; 9, 10, 11, 20, 48,
56, 61, 63, 64, 65, 97, 98, 90) and `test_an_item_since_deleted_is_never_sent_even_if_handed_over`
(35, 41, 42: the deleted check is a second guard behind `sharing.item`'s refusal, notes 22, so
`sharing.item` is a stand-in there that hands the deleted row over; the module's own neighbour,
stubbed as lane 19's spy was, since nothing else reaches the guard). Rows are hand-made in one
transaction (links, items, shares with set times); the remote users come through
`manage.apply_directory`, Maggie removed by a second directory, Homer set inactive by hand.
Tried first on a scratch copy of serve.py (notes 1): these 16 failed, the 10 below passed.

Queued:
- `x_shared_items__mutmut_37`: remove: the `False` default of `getattr(obj, "deleted", False)` is never read: every shareable kind is a Record with `deleted` (sharing.item reads `obj.deleted` itself); `obj.deleted` says the same.
- `x_shared_items__mutmut_40`: remove: the same default, dropped: no object without `deleted` reaches it.
- `x_shared_items__mutmut_43`: remove: the same default, made True: no object without `deleted` reaches it.
- `x_shared_items__mutmut_59`: remove: the year fallback `or str(getattr(obj, "year", ""))` decides nothing: every kind has a `name` (the tax book's and giving plan's are properties) but the gift plan, whose name is its person's, set on the next line; this change only alters the value that line overwrites.
- `x_shared_items__mutmut_60`: remove: the year fallback, as for 59.
- `x_shared_items__mutmut_62`: remove: the year fallback, as for 59.
- `x_shared_items__mutmut_66`: remove: the year fallback, as for 59.
- `x_shared_items__mutmut_67`: remove: the year fallback, as for 59.
- `x_shared_items__mutmut_68`: remove: the year fallback, as for 59.
- `x_shared_items__mutmut_76`: equivalent: with the `if obj.ownerId` guard gone, an ownerless person's `s.get(User, None)` answers None as the guard does (SQLAlchemy only warns, "fully NULL primary key identity cannot load any object"); no output differs. Keeping the guard avoids the warning and a future SQLAlchemy error.

Proof: `dongryphon/MoolaKata:47449548450`, success: killed 16, survived 10 (exactly the 10 queued).

Doubts for the coordinator:
- 59 to 68 (the year fallback, and the `name` default with it): the whole `or str(getattr(obj, "year", ""))` could go as `name = getattr(obj, "name", "")`, or the gift plan's name set first and every other kind read as `obj.name`; the killed 56, 61, 63 to 65 are only crashes on a gift plan, which a rewrite would keep covered by the same test.
- An ownerless person shared to a remote user is a hand-made shape (a user's own person has no owner, S10.10.1); I didn't check that the Share dialog lets anyone share one. The "?" owner (97, 98) is pinned from it.
- The second guard's stand-in replaces `sharing.item` (another module of the server, not an outside boundary), notes 6 vs 22; it's the only way the guard's result can be seen.

## Batch 36

`serve._paths` (24). Its code is the same at 849031dd and MojoKata main 242f5840 (notes 25).

Files: `web/server/tests/test_link_serve.py`.

Counts (24): killed 20, standing 0, queued 0, bug 4, still left 0.

Killed: by `test_each_kind_sends_the_documents_its_screens_read_as_its_viewer_reads_them`
(an account, portfolio, budget, tax book and projection of Jane's, made through the save, shared
at Read with a remote Bart on a hand-made link; `work_out`'s paths for each item, rows left out,
and each document's content: the account's id, series points, holdings total 70.00, whole history
newest first as a page with offset 0 and a limit covering its total; the tax book's id and year,
its panels' year; the portfolio's and projection's ids; 15, 26, 27, 51, 52, 59, 60, 99, 100,
137 to 140, 146, 147, 154, 155) and `test_a_giving_plan_sends_its_owners_giving_never_its_viewers`
(this year's plan, with a donation of Jane's in 2025 and in 2026: the plan itself and only its
2026 donation, found by route, not by the year in the path; 168, 182, 186). The clock is fixed
at 2026-06-15. Tried first on a scratch copy of serve.py (notes 1): these 20 failed, the 4 below passed.

Bug (one bug, four survivors; test `test_a_giving_plan_travels_under_its_own_year`, xfail strict):
- `x__paths__mutmut_172`: bug: `_paths` reads a giving plan's year from its item's name, but `shared_items` names it "Giving plan 2025" (never digits), so `year` is always None: its documents travel as `/giving?year=None` and `/giving/donations?year=None`, worked out for the current year, and another year's plan sends nothing (`plan_for` refuses it, the path is skipped). The right answer: its own year's documents under `/giving?year=2025` and `/giving/donations?year=2025`. Passing None for `year` changes nothing while it is always None.
- `x__paths__mutmut_176`: bug: the same; `get_giving`'s year dropped (None by default).
- `x__paths__mutmut_181`: bug: the same; `list_donations`' year passed as None.
- `x__paths__mutmut_185`: bug: the same; `list_donations`' year dropped.

Proof: `dongryphon/MoolaKata:47457705485`, success: killed 20, survived 4 (exactly the 4 bug items).

Doubts for the coordinator:
- The giving bug has a second half on the receiving side: the linked Giving screen (`web/ui/screens/linked.js`, `GivingYear year=${r.name}`) asks for `/giving?year=<the item's name>`, i.e. "Giving plan 2025", so even a fixed server key wouldn't match until the screen reads the year from elsewhere (the item carries none). `test_giving.py`'s `test_a_plan_sent_across_a_link_is_the_plan_itself` builds an Item named "2026", a shape `shared_items` never makes, and its clock year is 2026, which is why 172 to 185 survived it.
- Not this batch's, seen on the way: `_rows` gets nothing for tax books: `taxes.list_books` answers a `BooksView` (a dict with `books`, `waiting`), not a list, so iterating it yields keys and no tax book ever travels with its row (path ""). The test leaves rows out of its path assertion so as not to pin that; it may be a bug for `_rows`' batch.
- Filed: the giving plan's year bug (172, 176, 181, 185) is MojoKata/MoolaKata#820, named in `test_a_giving_plan_travels_under_its_own_year`'s xfail reason.

## Batch 37

`serve._rows` (31) and `serve.work_out` (9). Their code is the same at 849031dd and MojoKata main (notes 25).

Files: `web/server/tests/test_link_serve.py` (`_to_bart` takes the items whose share includes receipts).

Counts (40): killed 32, standing 3, queued 3, bug 2, still left 0.

Killed: by `test_each_shared_item_crosses_with_its_row_as_its_list_shows_its_viewer` (an
account, portfolio, budget, projection and gift plan of Jane's shared with a remote Bart: each
crosses with its row, path "", as its list answers Bart, by id and name; `_rows` 12 to 25, 33 to
46), `test_a_gifts_documents_cross_only_with_include_receipts` (two gift plans, each with a gift
keeping a receipt, one shared with Include receipts: its gift crosses with the receipt, the
other's with none; `work_out` 39, 43) and `test_an_items_files_are_sent_for_the_item_not_for_one_viewer`
(an account's receipt and a tax book's W-2 file, both shared with Include receipts, are keyed by
viewer "", which `removals_for` reads as an item's file, never as a person taken off; 58, 70).
Tried first on a scratch copy of serve.py (notes 1): these 32 failed, the 8 below passed.

Standing:
- `x_work_out__mutmut_40`: standing: filter: a gift's documents without Include receipts are already left out by the access view (`ReceiptTarget`'s `carried` needs the gift plan share's `includeReceipts` for a remote user), so `_without_documents` strips an empty list; making it run for other kinds instead changes nothing either.
- `x_work_out__mutmut_41`: standing: filter: the same, the strip never run.
- `x_work_out__mutmut_42`: standing: filter: the same, the strip never run.

Queued:
- `x__rows__mutmut_58`: remove: the `isinstance(row, dict) and "id" in row` guard filters nothing a list route answers: every list's rows are records with an id; only the tax books' `BooksView` (the bug below) yields anything else, its keys "books" and "waiting", neither holding "id", so `or` answers the same.
- `x_work_out__mutmut_13`: equivalent: the viewer's Caller made with `admin=None` for False: nothing reached reads it but as a truth value.
- `x_work_out__mutmut_17`: equivalent: the viewer's Caller made an admin: no list or document route an item crosses with reads `Caller.admin` (only Settings, categories, prices, users, alerts, the dashboard and the session do), so the viewer sees the same.

Bug (one bug, two survivors; test `test_a_shared_tax_book_crosses_with_its_row`, xfail strict):
- `x__rows__mutmut_26`: bug: `_rows` iterates `taxes.list_books`' answer as a list, but it is a `BooksView` (a dict of `books` and `waiting`), so its rows are its keys and a shared tax book never crosses with its row (path ""), though S11.3.1.3 sends a tax book as its own rows, the book's among them; the linked list then shows the item's name for the book's label (`linked.js`, `r.row?.label || r.name`). The right answer: the book's row as the tax books' list shows it to its viewer (id, year 2025). Renaming the key changes nothing while no row crosses.
- `x__rows__mutmut_27`: bug: the same; the key upper-cased.

Proof: `dongryphon/MoolaKata:47463284904`, success: killed 32, survived 8 (exactly the 8 standing, queued and bug items).

Doubts for the coordinator:
- 40 to 42 are counted standing (the brief's access-view filter) rather than killed under notes 22: the strip repeats the access view's own rule, and a hand-made shape to show it would need `gifts_view` stood in for (another module of the server).
- 17: a remote viewer made admin changes nothing today only because no route reached reads the flag; if the owner wants "a remote person is never an admin here" pinned, nothing short of a route that reads it can show it.
- Filed: the tax book's row bug (26, 27) is MojoKata/MoolaKata#822, named in `test_a_shared_tax_book_crosses_with_its_row`'s xfail reason.

## Batch 38

`serve.receipt_files` (41). Its code is the same at 849031dd and MojoKata main (notes 25).

Files: `web/server/tests/test_link_serve.py`.

Counts (41): killed 41, standing 0, queued 0, bug 0, still left 0.

Killed: by `test_an_accounts_receipts_cross_with_their_files_and_what_was_read_from_them` (all 41).
Checking with two live transactions and one deleted, Savings with one; a read PNG on a live
transaction (date, amount and payee saved through the receipt's edit, its text set by hand as
the reader's worker writes it), a PDF with no page to draw (no thumbnail, nothing read) on the
account itself, and six that stay home: one detached, one on the deleted transaction (deleting a
transaction leaves its receipt link live, so this guard is reached through the API), one pruned
(`retention.mark_pruned`), one deleted while still attached (by hand: a receipt is deleted only
once nothing links to it, S9.7, so this is the second guard of notes 22), one on Savings'
transaction, one on Savings itself. The whole result is asserted in both row orders
(`reverse_unordered_selects`, as other lanes do), so a skipped link stopping the loop (48) shows
whatever order the store gives; the thumbnail is checked as the data URL the receiving side keeps
(`changes.THUMBNAIL`, S11.9.6.5) holding the bytes `/receipts/{id}/thumbnail` serves. The list's
order isn't pinned: no caller reads it (`work_out` keys files by id, `allowed_file` uses `any`).
Tried first on a scratch copy of serve.py (notes 1): all 41 failed.

Also added, counted for no survivor: `test_a_receipts_thumbnail_crosses_named_as_the_webp_it_is`
(xfail strict, "mutation bug: ..."), see the doubts.

Proof: `dongryphon/MoolaKata:47468827468`, success: killed 41.

Doubts for the coordinator:
- Seen on the way (not a survivor: 67 and 68 are killed by the receiver's rule): a thumbnail is a WebP (S9.5; the local route serves it as `image/webp`), but `receipt_files` and `document_files` send it as `data:image/jpeg;base64,...`. Browsers sniff the image, so nothing shows wrong, but the label is. I wrote `test_a_receipts_thumbnail_crosses_named_as_the_webp_it_is` (xfail strict) for it; file it, or drop the test if the label isn't worth an issue.
- A receipt attached to two transactions of the account (or to one and the account) crosses once, its `transactionId` the first link the store returns: a tie left to row order (notes 16a). Nothing on the receiving side reads `transactionId` today, so I didn't pin or xfail it.
- Filed: the thumbnail's label (a WebP sent as image/jpeg) is MojoKata/MoolaKata#826, named in `test_a_receipts_thumbnail_crosses_named_as_the_webp_it_is`'s xfail reason.

## Batch 39

`serve.document_files` (31), `serve.allowed_file` (2) and `serve._hash` (7). Their code is the same at 849031dd and MojoKata main (notes 25).

Files: `web/server/tests/test_link_serve.py` (`_filed` makes a tax book's document; `remove` imported at the top).

Counts (40): killed 35, standing 0, queued 5, bug 0, still left 0.

Killed: by `test_a_tax_books_document_files_cross_named_by_form_and_issuer_with_what_was_read`
(`document_files` all but 11; a 2025 book with a W-2 whose PNG was read (date saved through the receipt's edit,
text set by hand as the reader's worker writes it), a 1099-INT with no issuer and a PDF with no
page to draw (no thumbnail), a 1098 with no file, and three that stay home: a document deleted
through the save (its file stays live), a pruned file (`retention.mark_pruned`), a file deleted
by hand while still a document's (S9.7's second guard, notes 22); and a 2024 book's W-2 file.
The whole result is asserted in both row orders (`reverse_unordered_selects`), so a skipped
document stopping the loop (26) shows), `test_a_file_is_the_links_only_when_its_account_or_tax_book_is_shared_with_receipts`
(`allowed_file` 12, 13: two accounts, one shared with Include receipts, one without, a tax book
with it, and a receipt of no item: only the ticked account's receipt and the book's file are
allowed) and `test_a_document_hashes_as_its_content_whatever_order_its_keys_were_made_in`
(`_hash` 3, 6, 8; a direct test of the helper, notes 2). Tried first on a scratch copy of
serve.py (notes 1, 30): these 35 failed, the 5 below passed.

Queued:
- `x_document_files__mutmut_11`: equivalent: with the `receiptId.is_not(None)` filter gone, a document with no file reaches `s.get(Receipt, None)`, which answers None (SQLAlchemy only warns, "fully NULL primary key identity cannot load any object") and the `r is None` check skips it; no output differs (as batch 35's 76).
- `x__hash__mutmut_4`: equivalent: `separators=None` hashes the same bodies apart and alike: a hash is only ever compared with one this same function made (`LinkSent`, kept here, never sent or read elsewhere), so any fixed separators give the same changes.
- `x__hash__mutmut_7`: equivalent: the same, separators dropped (the default).
- `x__hash__mutmut_9`: equivalent: the same, the item separator "XX,XX" (no JSON value holds an unescaped one, so bodies stay told apart).
- `x__hash__mutmut_10`: equivalent: the same, the key separator "XX:XX".

Proof: `dongryphon/MoolaKata:47472220810`, success: killed 35, survived 5 (exactly the 5 queued).

Doubts for the coordinator:
- The file's type: link-protocol.md §4.4 says a change's `files` carry "no type: the receiver finds that from the bytes", and `changes.py` never reads it ("never the type the change names"), yet `receipt_files` and `document_files` both send `contentType`, and this batch's test pins it as batch 38's does (33 to 35). If the protocol holds, the key goes and these become `remove:` (and batch 38's alike).
- `meta.amount` is always None for a document's file, even when an amount was read from it; the test's file has none read, so that dropping isn't pinned. `meta.documentId` and `transactionId` are read by nothing on the receiving side today (`linked.js` shows payee, date, amount).
- `_hash`'s `sort_keys` (3, 6, 8) is killed by a direct test of the helper; I didn't find whether any document worked out today differs only in key order for the same content, so through `change_for` it may change nothing.

Ruling (coordinator, on doubt 1): the protocol holds, a file crosses with no type; the
`contentType` key is filed as MojoKata/MoolaKata#829. The tests of batches 38 and 39 no longer
pin it. The 6 changes they killed only through that key become `remove:` under #829 (batch 38's
count is killed 38, queued 3; this batch's killed 32, queued 8):
- `x_receipt_files__mutmut_55`: remove: the `contentType` key (#829); renamed "XXcontentTypeXX".
- `x_receipt_files__mutmut_56`: remove: the `contentType` key (#829); renamed "contenttype".
- `x_receipt_files__mutmut_57`: remove: the `contentType` key (#829); renamed "CONTENTTYPE".
- `x_document_files__mutmut_33`: remove: the `contentType` key (#829); renamed "XXcontentTypeXX".
- `x_document_files__mutmut_34`: remove: the `contentType` key (#829); renamed "contenttype".
- `x_document_files__mutmut_35`: remove: the `contentType` key (#829); renamed "CONTENTTYPE".

## Batch 40

`serve.change_for` (24), `serve.removals_for` (2) and `serve.sealed_receipt` (10). Their code is the same at 849031dd and MojoKata main (notes 25). First, in its own commit (92ad3f6e), batches 38 and 39's tests stopped pinning `contentType` (the Ruling under batch 39).

Files: `web/server/tests/test_link_serve.py` (`_paired` sets a link's peer key and copy key and makes this server's link key; `_opened` opens what `change_for` sends as the copy does; `_bart_and_lisa`, `_unshare`).

Counts (36): killed 24, standing 0, queued 12, bug 0, still left 0.

Killed: by `test_a_link_sends_each_change_once_naming_the_items_it_touches` (`change_for` all
but 106, 126, 133: Jane's account, with a receipt and Include receipts, shared with Bart and
Lisa, and her portfolio with Bart, on a link paired with a hand-made peer and copy key; each
change opened with the copy's key (`changes.open_part`). The first, full: every item's whole
row (kind, name, owner, sharedAt, viewers, includeReceipts, version 1), every document and the
file; then nothing for the same `have`; Lisa's share taken off: only the account's row again
(viewers Bart, version 2), no docs or files, and Lisa's documents in `docsRemoved` by item,
path and viewer; the receipt detached: its id in `filesRemoved`, `docsRemoved` empty),
`test_a_paused_link_sends_what_was_taken_off_and_counts_each_once` (`removals_for` 34, 36: an
item unshared and one narrowed, the signed change whole, newly both; asked again, the same
change and newly none) and `test_a_receipt_is_sealed_only_to_a_peer_copys_key` (`sealed_receipt`
25: with no copy key the refusal's text, with no such receipt a ChangeError; and the sealed file
opening with the copy's key to the receipt's bytes, its hash the digest). Tried first on a
scratch copy of `moolakata` (notes 1, 30; a broken copy failed first): these 24 failed, the 12
below passed. Nothing stubbed: the peer's keys are set on the hand-made link as a pairing
leaves them.

Queued:
- `x_change_for__mutmut_106`: remove: `items.values() if full else item_rows`: a full change empties `sent`, so `item_rows` already holds every item; the branch only changes the items' order on a full change (`every_share`'s order, not declared, against `item_rows`' by id), which only Activity reads (its first 20 names, `receive.shares_of`). Dropping it gives a full change the same declared order as the others (notes 16a).
- `x_change_for__mutmut_126`: remove: `docs if full else changed_docs`: a full change empties `sent`, so every document's hash differs from none and `changed_docs` already holds every document, in `docs`' order; the two lists are the same.
- `x_change_for__mutmut_133`: remove: `docs if full else changed_files`: the same, for files.
- `x_sealed_receipt__mutmut_33`: equivalent: unread name: the scratch folder `links-out` is read only through the path returned, which its two callers stream or send and then remove; no requirement names it and nothing else looks there.
- `x_sealed_receipt__mutmut_34`: equivalent: unread name: the same, the folder upper-cased.
- `x_sealed_receipt__mutmut_38`: mark: the scratch file's random name's length (`token_hex(12)`), a value no requirement names (notes 14); `None` gives 32 bytes.
- `x_sealed_receipt__mutmut_39`: mark: the same, 13 bytes.
- `x_sealed_receipt__mutmut_40`: equivalent: unread name: the scratch file's `.mkr` suffix; the file is only opened through the path returned and removed once sent, and no sweep reads `links-out`.
- `x_sealed_receipt__mutmut_41`: equivalent: unread name: the same, `.MKR`.
- `x_sealed_receipt__mutmut_74`: mark: the chunk size the sealed file is hashed in (`1 << 16`), a tuning value (notes 14); `read(None)` reads it whole, the same hash.
- `x_sealed_receipt__mutmut_76`: mark: the same, `2 << 16`.
- `x_sealed_receipt__mutmut_77`: mark: the same, `1 << 17`.

Proof: `dongryphon/MoolaKata:47476356558`, success: killed 24, survived 12 (exactly the 12 queued).

Doubts for the coordinator:
- 106: on a full change the items keep `every_share`'s order, not declared (notes 16a); on any other they are sorted by id. Only Activity's "first 20 names" reads the order. I queued the branch as `remove:` rather than writing an xfail for an order no requirement names; the owner may prefer "a change's items by id" pinned once the branch goes.
- Seen on the way, not survivors: `sealed_receipt` answers a missing receipt with "the peer's copy has no access key yet" (the route only reaches it after `allowed_file`, so a peer never sees it; `manage._deliver_file` could). Its read transaction also makes this server's link key if none exists yet (`keys.public_of`), which a read transaction can't write; it's only reached after a pairing has made the key, so the test makes it first (`_paired`).
- A sealed file left in `links-out` by a crash between writing and sending is never swept (nothing else reads the folder); it is sealed to the peer, so nothing readable stays, only space.

## Batch 41

`serve.stream_file` (5), `serve._newest` (1) and `serve._records` (19). Their code is the same at 849031dd and MojoKata main (notes 25).

Files: `web/server/tests/test_link_serve.py` (`_list_doc` makes a transactions document of set records per day; `_reassembled` puts pieces together as `changes` does).

Counts (25): killed 12, standing 0, queued 13, bug 0, still left 0.

Killed: by `test_a_long_list_comes_in_pieces_of_whole_days_oldest_first_none_larger_than_a_part`
(4000 days of 1, 3 and 2 records of uneven sizes, over a part: the pieces put together as the
receiver does are the list, the first without `append` and each after with it, every other key
of the document and its body kept, none empty, none as large as a part, and each piece's newest
day before the next one's oldest; `_records` 24, 34, 40, 42, 44, 45),
`test_a_long_list_all_of_one_day_is_one_piece` (1500 to 1503 records of one day, longer than a
piece: the document as it is; 38, 39, 46, 47, and 40, 44 again; 45 spins forever on a one-day
list, which is why the test above makes it fail at once), `test_a_document_that_isnt_a_list_of_records_is_one_piece`
(a list, a text, no body, `items` not a list, a long body without `items`: each its own one
piece; `_records` 7) and `test_an_entry_holding_no_date_travels_first_and_moves_no_parts_date`
(through `split`, a change over a part: an unread receipt file holding no date travels in the
first part, and each part's `through` is the newest date of its documents; `_newest` 7). All
direct tests of `_records` and `split` with plain values and the real `PART_BYTES`; nothing
stubbed. Tried first on a scratch copy of serve.py (notes 1, 30; a broken copy failed first):
these 12 failed, the 13 below passed.

Queued:
- `x_stream_file__mutmut_7`: mark: the chunk size a sealed file is streamed in (`1 << 16`), a tuning value (notes 14); `read(None)` sends it whole in one chunk.
- `x_stream_file__mutmut_9`: mark: the same, `2 << 16`.
- `x_stream_file__mutmut_10`: mark: the same, `1 << 17`.
- `x_stream_file__mutmut_11`: remove: `missing_ok=True` on the sealed file's removal: nothing else removes it (a random name in `links-out`, which nothing sweeps, batch 40), and the `finally` runs only once the stream has opened it, so it is always there; `missing_ok=None` (False) changes nothing.
- `x_stream_file__mutmut_12`: remove: the same, `missing_ok=False`.
- `x__records__mutmut_14`: mark: the quarter of a part a list must be over to be cut (`PART_BYTES // 4`), a tuning value no requirement names (S11.4 names the 4 MB part only); `<` moves it by one byte.
- `x__records__mutmut_15`: equivalent: `PART_BYTES / 4`: `PART_BYTES` (4 MiB) is a multiple of 4, so the float 1048576.0 compares with an int size as 1048576 does.
- `x__records__mutmut_16`: mark: the same threshold made a fifth of a part.
- `x__records__mutmut_22`: mark: a piece's size counted from 1 byte, not 0: the quarter-part piece size (tuning, notes 14) one byte smaller.
- `x__records__mutmut_26`: mark: `and start == end` makes every piece one record and the rest of its day: still whole days, oldest first, packed by `split` into the same at-most-4 MB parts; only the piece size, a tuning value, changes.
- `x__records__mutmut_27`: mark: the piece size's bound `<=` for `<` (tuning, one byte).
- `x__records__mutmut_28`: equivalent: `PART_BYTES / 4` in the piece size, as 15.
- `x__records__mutmut_29`: mark: pieces a fifth of a part (tuning).

Proof: `dongryphon/MoolaKata:47481897341`, success: killed 12, survived 13 (exactly the 13 queued).

Doubts for the coordinator:
- 26: I read the piece size as tuning because every rule S11.4 states (whole records up to a date, oldest first, parts of about 4 MB) holds with one-day pieces; only the number of pieces, and so of `append` entries each repeating the document's keys, grows. If the owner holds that a piece is about a quarter of a part, 14, 16, 22, 26, 27 and 29 can be pinned at the real `PART_BYTES`.
- 45 (`start = 1`) never ends on a list whose two newest records share a day (a spin, no memory growth); the long-list test fails it at once, but the one-day test alone would time out under it.
- A single day's records over a part travel as one piece larger than a part (`split` gives it a part of its own): S11.4's "about 4 MB" doesn't say what a day larger than a part does; nothing pins it.

Ruling (coordinator, on batch 41): doubt 1 stands as `mark:` (14, 16, 22, 26, 27, 29 as queued);
doubt 3 (a day's records over a part) goes to the owner's walk.

## Batch 42

`serve.split` (38) and `signing._lines` (1). Their code is the same at 849031dd and MojoKata main (notes 25).

Files: `web/server/tests/test_link_serve.py` (`_sized`, `_doc_of`, `_file_of`, `_change` make
entries of an exact size as a part counts them); `web/server/tests/test_signing_text.py` (new:
signing.py had no file of this lane's, and `test_links.py` and `test_link_parts.py` are shared
by the links lanes; notes 15).

Counts (39): killed 34, standing 0, queued 5, bug 0, still left 0.

Killed: by `test_a_change_of_at_most_a_part_travels_whole` (documents and files of exactly
`PART_BYTES` together: the change itself, one part; a byte more: two parts; `split` 20),
`test_a_large_change_fills_each_part_up_to_a_part_oldest_first_its_first_carrying_the_rest`
(two documents and two files given out of date order, sized half and half a part, then a
quarter and three quarters: two parts, each filled to exactly a part, oldest first; the whole of
each part asserted: the first with the change's seq, items and removals, every later one at the
change's `asOf`, `full` False, no items or removals; each part's `progress` through, bytes and
total; `split` 9 to 14, 30, 31, 37, 63, 64, 73, 74, 77 to 99, 101, 103; 9 to 14, 30, 31, 37 and 63
also by batch 41's `test_an_entry_holding_no_date_travels_first_and_moves_no_parts_date`) and
`test_a_call_and_its_answer_are_signed_over_their_lines_joined_by_newlines` (both schemes: the
signature verifies over the text link-protocol.md §3 and connector-protocol.md §3 name, built
on its own, as the peer or the Connector builds it; `_lines` 2). Direct tests with plain values
and the real `PART_BYTES`; nothing stubbed. Tried first on a scratch copy (notes 1, 30; a broken
copy failed first): these 34 failed, the 5 below passed.

Queued:
- `x_split__mutmut_19`: remove: the `or 1` on the first total decides nothing: a sum of 0 is within a part either way and returns the change as it is; the total a part reports is counted again after the documents are cut.
- `x_split__mutmut_41`: equivalent: with "docs" no longer left out of `head`, the first part's `"docs": []` that follows sets it anyway; only the key's place in the part's dict moves, and `changes.seal_part` rebuilds the part key by key (`REGISTRY`, `CONTENTS`), so no output differs.
- `x_split__mutmut_42`: equivalent: the same, "DOCS".
- `x_split__mutmut_43`: equivalent: the same for "files", set by `"files": []`.
- `x_split__mutmut_44`: equivalent: the same, "FILES".

Proof: `dongryphon/MoolaKata:47485142456`, success: killed 34, survived 5 (exactly the 5 queued).

Doubts for the coordinator:
- 20, 64 and 101 are killed by pinning the part's bound at exactly `PART_BYTES` (a change of exactly 4 MiB travels whole; a part may be filled to exactly 4 MiB, the next part counted from 0). I read the 4 MB part as the size S11.4 names (notes 14: a named limit is pinned), not as tuning; if the owner reads S11.4's "about 4 MB" as making the part size tuning, these three become `mark:`.
- 41 to 44: the `not in ("docs", "files")` filter on `head` could go with them (`cur` sets both keys right after); queued `equivalent:` rather than `remove:` since the line also builds `head`'s other keys.

## Batch 43

`signing.sign_request_digest` (8), `signing._answer_lines` (10), `signing.asked_of` (3), `signing.verify_answer` (1) and `signing.Nonces.first` (2). Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Files: `web/server/tests/test_signing_text.py` (the call's headers now read through starlette's `Headers`, as the receiver reads them, so no test is stricter than HTTP about a header name's case, notes 18); `web/server/tests/test_signing_nonces.py` (new: signing.py's nonce rules; `test_links.py` and `test_link_parts.py` are shared, notes 15); `web/server/tests/test_link_serve.py` (notes 33's split test, below; `test_a_long_list_all_of_one_day_is_one_piece`'s docstring narrowed to a day that fits in a part).

Counts (24): killed 14, standing 0, queued 10, bug 0, still left 0.

Killed: by `test_a_calls_nonce_is_16_random_bytes_base64url` (link-protocol.md §3.1 and connector-protocol.md §3 name 16 random bytes, base64url; `sign_request_digest` 9, 10), `test_a_call_and_its_answer_are_signed_over_their_lines_joined_by_newlines` (batch 42's: the answer's signature verifies over the text §3.3 names, built on its own; `_answer_lines` 1, 2, 3, 4, 8, 9, 10, 11, 16, 17), `test_an_answer_signed_by_another_key_is_refused_naming_who_should_have_signed` (both schemes: the refusal's code and words, which the link shows as its state, S12.11.1.1; `verify_answer` 57) and `test_a_nonce_is_kept_its_two_minutes_while_older_ones_are_forgotten` (a nonce seen at 0 and one at 100; at 121 only the first is forgotten, the second still refused; `Nonces.first` 8). Direct tests with plain values; nothing stubbed. Tried first on a scratch copy of the package (notes 1, 30; the unchanged copy passed, a broken one failed): these 14 failed, the 10 below passed.

Queued:
- `x_sign_request_digest__mutmut_41`: equivalent: the `MK-Link-Time` header's name as `MK-Link-time`: an HTTP header's name is the same in any case (RFC 9110 §5.1); the receiver reads it lower-cased through starlette's `Headers`, the Connector as HTTP does (notes 18).
- `x_sign_request_digest__mutmut_42`: equivalent: the same, `MK-Link-TIME`.
- `x_sign_request_digest__mutmut_45`: equivalent: the same for `MK-Link-Nonce` (`nonce`); `Signed.nonce` carries the value the client keeps.
- `x_sign_request_digest__mutmut_46`: equivalent: the same, `NONCE`.
- `x_sign_request_digest__mutmut_49`: equivalent: the same for `MK-Link-Signature` (`signature`).
- `x_sign_request_digest__mutmut_50`: equivalent: the same, `SIGNATURE`.
- `x_asked_of__mutmut_6`: equivalent: `scheme.lower("NONCE")` lower-cases the whole name, so it is the same string as `scheme.lower("nonce")`.
- `x_asked_of__mutmut_16`: equivalent: the same for `scheme.lower("KEY")`.
- `x_asked_of__mutmut_17`: equivalent: a call with a nonce and no key header (refused `unsigned`, its refusal still signed, `gate.refusal`) names the caller fingerprint of `unb64("XXXX")` in place of the empty key's: the answer's caller line is checked only by a caller against its own key's fingerprint, and a call with no key has no caller; neither value is any key's fingerprint, so no caller's check differs. See the doubts.
- `xǁNoncesǁfirst__mutmut_7`: equivalent: `popitem(last=None)`: `OrderedDict.popitem` reads `last` as a truth value, so None pops the oldest as False does.

Also added, counted for no survivor: `test_a_day_larger_than_a_part_is_split_into_parts_of_whole_records_by_date_then_id` (xfail strict, "walk: a day's records larger than a part are split, whole records by date then id (#839)"), notes 33: a day of 6000 records (about 6 MB) after a day of 3, newest first by date then id, through `split`: no part larger than a part and the parts together are the list. Today the whole list is one piece (the cut reaching into the big day takes all of it, and the small day with it) and travels as one part larger than a part; checked with `--runxfail` that it fails there.

Proof: `dongryphon/MoolaKata:48238371096`, success: killed 14, survived 10 (exactly the 10 queued).

Doubts for the coordinator:
- 41 to 50: settled `equivalent:` by notes 18 (HTTP is the judge of a header name's case). Batch 42's test read the call's headers from the plain dict with exact case, which would have killed 45, 46, 49 and 50 by being stricter than HTTP; it now reads them as the receiver does.
- `asked_of` 17: a missing key gives the empty key's fingerprint, an unreadable one "" (the `except ValueError`). If the owner wants one rule ("a call whose key can't be read answers no caller", ""), it is `shape:` and a test can pin it then.
- #839 item 6 (a linked document's meta drops `amount`, `documentId` and `transactionId`): batches 38 and 39's tests still pin those keys in `meta` (`transactionId`, `documentId`, `amount`); the area PR that drops them needs those assertions changed. I didn't change or xfail them here, as notes 33 named only item 8 for this lane.

## Batch 44

`signing.verify_request` (20), `linked._mine` (2), `linked._chosen` (6) and `linked._colours` (5). Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25). Also the coordinator's ruling on batch 43's doubt 3 (#839 item 6), below.

Files: `web/server/tests/test_signing_refusals.py` (new: `verify_request`'s refusals; `test_link_parts.py` is shared, notes 15); `web/server/tests/test_linked_households.py` (new: ui/linked.py had no file of this lane's; `test_copies.py` is lane 18's); `web/server/tests/test_link_serve.py` (batches 38 and 39's file tests, below).

Counts (33): killed 23, standing 2, queued 8, bug 0, still left 0.

Killed: by `test_a_calls_time_may_be_off_by_a_minute_and_not_more_by_the_receivers_clock` (60 seconds either way taken, 61 refused, with the receiver's clock given as `now`, far from the real time; the refusal's words; `verify_request` 56, 59, 61, 66, 67, 68), `test_a_call_signed_by_another_key_than_it_names_is_refused` (93, 98, 99, 100), `test_a_nonce_is_refused_again_from_its_key_and_taken_from_another` (the same nonce from a second key taken, from the first again refused, in its words; 102, 113, 114) and `test_each_household_counts_your_items_in_your_colour_the_next_free_one_until_you_choose` (seven hand-made active links by id, Jane named by two items of the first and one of each other, John by one of the first two; Jane's chosen amber for the third, made through the save: each household's colour, its chosen record's id and version, and its count; the palette's six, then the first again; `_mine` 10, `_chosen` 3, 4, 8, 9, `_colours` 13, 15, 16, 18, 19). Calls' headers are signed over the text link-protocol.md §3.1 names, built in the test, and read through starlette's `Headers`; nothing stubbed. Tried first on a scratch copy (notes 1, 30; the unchanged copy passed, a broken one failed): these 23 failed, the 10 below passed.

Standing:
- `x__chosen__mutmut_5`: standing: filter: `LinkColour.userId == user_id` dropped: LinkColour is per-user (schema.md §7), so the caller's session (`db.read(user=c.id)`) sees only their own choices.
- `x__chosen__mutmut_6`: standing: filter: `LinkColour.deleted == false()` dropped: the access view holds only live rows.

Queued:
- `x_verify_request__mutmut_16`: equivalent: `scheme.lower("KEY")` lower-cases the whole name: the same string as `scheme.lower("key")`.
- `x_verify_request__mutmut_22`: equivalent: the same, `"TIME"`.
- `x_verify_request__mutmut_27`: equivalent: the same, `"NONCE"`.
- `x_verify_request__mutmut_33`: equivalent: the same, `"SIGNATURE"`.
- `x_verify_request__mutmut_44`: mark: the shortest nonce taken (8 characters; 9 here), a bound no requirement or protocol doc names (notes 14): §3.1 names 16 random bytes, 22 characters, and `test_link_parts.py` already refuses 7.
- `x_verify_request__mutmut_45`: mark: the same, `8 <`.
- `x_verify_request__mutmut_46`: mark: the longest nonce taken (64; 63 here), the same; 65 is already refused.
- `x__mine__mutmut_7`: remove: the `or "[]"` on `LinkedItem.viewers` is never read: the column is NOT NULL, written only as `json.dumps` of a list, and the access view `json_each`es it, so an empty value can't reach `_mine` through the caller's session.

#839 item 6 (coordinator's ruling on batch 43): the two file tests compare each file only as far as they state it (`_stated`: each stated key of the file and of its meta, so a missing or renamed stated key still fails); a document's meta is stated as date, payee and text, and `test_a_tax_books_document_file_crosses_with_no_amount_document_or_transaction` (xfail strict, "walk: ... (#839)") states it holds nothing else. The changes those keys' code killed become remove: (the area PR removes the code), counted under batch 39 (its count becomes killed 24, queued 16):
- `x_document_files__mutmut_54`: remove: the meta's `amount` key (#839 item 6); renamed "XXamountXX".
- `x_document_files__mutmut_55`: remove: the same, "AMOUNT".
- `x_document_files__mutmut_62`: remove: the meta's `transactionId` key (#839 item 6); renamed "XXtransactionIdXX".
- `x_document_files__mutmut_63`: remove: the same, "transactionid".
- `x_document_files__mutmut_64`: remove: the same, "TRANSACTIONID".
- `x_document_files__mutmut_65`: remove: the meta's `documentId` key (#839 item 6); renamed "XXdocumentIdXX".
- `x_document_files__mutmut_66`: remove: the same, "documentid".
- `x_document_files__mutmut_67`: remove: the same, "DOCUMENTID".

The same projection also fixes batch 40's first commit: popping `contentType` left a renamed key ("XXcontentTypeXX") in the file, so the tests still killed batch 38's 55 to 57 and batch 39's 33 to 35, queued `remove:` under #829. Now they survive, as queued. An account's receipt keeps its `amount` and `transactionId` (the linked screen shows the amount; item 6 names a document's meta), so batch 38's test still states them. Tried on a scratch copy: of batch 38's `receipt_files` survivors only 55 to 57 pass; of batch 39's `document_files`, only 11, 33 to 35 and the eight above.

Proof: `dongryphon/MoolaKata:48248097471`, success, over the batch's 33 names and the 14 file-key changes above (`document_files` 33 to 35, 54, 55, 62 to 67; `receipt_files` 55 to 57): killed 23, survived 24 (exactly the batch's 10 standing and queued, and the 14).

Doubts for the coordinator:
- 44 to 46 (the nonce's 8-to-64-character bounds) queued `mark:` under notes 14, as no doc names them; `test_link_parts.py` already pins 7 and 65 refused. If the owner reads the bounds as a rule, a test taking 8 and 64 kills all three (and link-protocol.md §3.1 could name them).
- `households` lists the links in the order the store returns them (no `order_by`), a listing left to row order (notes 16a; #778). The test compares by link id; I didn't xfail an order no requirement names.
- `_colours` reads chosen colours without `LinkColour.deleted == false()` (unlike `_chosen`); in the caller's session the access view hides deleted ones, so nothing differs today. Not this batch's survivor.

## Batch 45

`linked._household` (13), `linked._state` (19), `linked._colour_create` (2) and `linked._colour_editable` (5). Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Files: `web/server/tests/test_linked_households.py` (`_link` makes one link bringing in one item naming the viewers given; `_choice` chooses a colour through the save and reads its record; `fixed` fixes the clock).

Counts (39): killed 34, standing 1, queued 4, bug 0, still left 0.

Killed: by `test_a_households_copy_shows_its_server_its_look_its_times_its_key_and_who_unlocked_it`
(Jane's household with an avatar, a last sync and a last pull, her colour chosen through the
save, its access key made through the admin's route and unlocked with its words, the copies'
monotonic clock fixed (the clock boundary, as `test_copies.py` sets it): the whole household,
the same in the list and on its copy's page, and the whole copy state, `unlockedBy`,
`unlockedAt` and `locksInSeconds` included; `_household` 7, 9, 11, 30 and `_state` 61, 63, 76,
81, 89, 91, 94, 97; `_household` 5, 15, 16, 23, 26, 29 also by batch 44's test),
`test_a_households_copy_is_found_while_it_shares_with_you_and_is_active_or_paused` (a paused
link's copy found; an unknown id, an ended, a pending, a deleted link and one naming only John
not found, each with the code and words; `_state` 13, 19, 20, 22, 23, 28 to 32),
`test_you_choose_a_colour_for_each_household_apart_from_another_persons` (Jane chooses for two
households, John for one of the same; `_colour_create` 13) and
`test_a_colour_choice_not_there_or_taken_back_is_not_found` with
`test_a_colour_choice_is_changed_only_by_its_own_person_while_it_stands` (through the save, a
change to a choice not there and to one taken back is refused 404 in its words; read without the
session's scoping (the brief's access-check kind), `_colour_editable` refuses John's choice and
Jane's taken-back one and hands back her standing one; `_colour_editable` 6, 12, 19 to 21). Also
`test_a_household_shows_no_avatar_sync_or_key_while_it_has_none`, the empty side of the first
test. Nothing stubbed but the copies' clock. Tried first on a scratch copy of the package (notes
1, 30; the unchanged copy passed, a broken one failed): these 34 failed, the 5 below passed.

Standing:
- `x__colour_create__mutmut_12`: standing: filter: `userId=ctx.caller.id` dropped from the `by_key` lookup: LinkColour is per-user (schema.md §7), so the save's session (`db.tx(user=c.id)`) sees only the caller's choices; John's choice for the same household doesn't stop Jane's (the test above shows it), as batch 44's `_chosen` 5.

Queued:
- `x__household__mutmut_1`: remove: `_household`'s `colour="teal"` default is never read: both callers (`households`, `_state`) pass the colour `_colours` worked out.
- `x__household__mutmut_2`: remove: the same default, upper-cased.
- `x__household__mutmut_34`: equivalent: `for_person=None` for False: `Copies.get` reads it only as a truth value (`if o is not None and for_person`), so neither marks the copy used.
- `x__state__mutmut_35`: equivalent: the same, in `_state`.

Proof: `dongryphon/MoolaKata:48256522169`, success: killed 34, survived 5 (exactly the 5 standing and queued).

Doubts for the coordinator:
- `_colour_create` 12 is counted standing (filter), as batch 44's `_chosen` 5, though the same lookup could be tried in an unscoped session like `_colour_editable`'s check; that needs a request carrying the server for `_colour_check`, which I didn't build by hand.
- `_colour_editable`'s check (`row.deleted or row.userId != caller`) is counted killed by the brief's access-check kind (a direct call in an unscoped session), not as a standing filter, since it refuses rather than filters.

## Batch 46

`linked._colour_register` (15), `linked._open` (7), `linked._note_viewed` (2) and `linked._mine_items` (1). Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Files: `web/server/tests/test_linked_households.py`; `web/server/src/moolakata/ui/linked.py` (a `# pragma: no mutate start`/`end` around `_colour_register`'s `save.register(...)`, its reason above it; nothing else).

Counts (25): killed 8, standing 15, queued 2, bug 0, still left 0.

Killed: by `test_a_locked_copys_items_documents_and_files_are_refused_until_its_key_is_entered`
(items, a document and files read while the copy is locked: each 423 `copy-locked` in its words;
`_open` 13, 14, 19 to 23) and `test_who_viewed_a_copy_is_recorded_again_from_the_hours_end_on`
(a direct call of `_note_viewed` at 0, an hour less a second and exactly an hour on: recorded,
not, recorded again; `_note_viewed` 8). `time.monotonic` is stubbed there (the clock boundary)
and `_viewed` set empty for the test.

Standing (import-time: `_colour_register` runs only while the module is imported, so mutmut
can't put its changes in force; what it registers is tested by
`test_a_colour_choice_is_made_changed_found_stale_and_taken_back_through_the_save`: the kind's
prefix; each save answering the household's copy as its page reads it (`read`); a change sending
only the colour and one sending only the household, the rest kept as it stands (`current`); a
change to an older version answered 412 with the copy as it is; taking it back recording when
and by whom, `deletedAt` and `deletedById` (notes 13a), the household back to the next free
colour (`delete`). Tried on a scratch copy, where each change is in force from the import: all 15
failed. The mark, checked with mutmut 3.8.0's own mutation of the file, drops exactly
`_colour_register`'s 30 changes and no other function's):
- `x__colour_register__mutmut_5`, `_6`, `_7`, `_8`, `_9`, `_10`, `_22` to `_30`: standing: import-time.

Queued:
- `x__note_viewed__mutmut_10`: equivalent: `srv.db.tx(user=None)`, a session naming neither user nor why, only inserts the Activity entry: such a session refuses only a read of a table with a view (schema.md §7.6), and Activity's entries aren't write-checked (§7.7), so the same entry is written. See the doubts.
- `x__mine_items__mutmut_9`: remove: the `or "[]"` on the copy's `Item.viewers` is never read: the column is NOT NULL (`copydb.py`) and written only as `json.dumps` of a list (`changes.py`), as batch 44's `_mine` 7.

Proof: `dongryphon/MoolaKata:48262019253`, success: killed 8, survived 2 (exactly the 2 queued), missing 15 (the `_colour_register` changes, no longer made under the mark).

Doubts for the coordinator:
- `_note_viewed` 8: the hour is in no requirement (S11.8 says only that who viewed linked data is recorded), so the hour itself is tuning (notes 14); I pinned only the boundary, reading `_viewed`'s entry as kept an hour and then gone, an expiry from its instant on (notes 9, 18), at the real `VIEWED_EVERY`. If the owner reads the whole throttle as tuning, 8 becomes `mark:`.
- `_note_viewed` 10: a session naming neither user nor why can write unchecked (schema.md §7.6 only refuses its reads). If the owner wants such a session refused outright, `Database._scope` would refuse it and 10 would then be killed by any viewed test; as the code is, `user=user_id` documents whose write it is.

## Batch 47

`links._copy` (28) and `links._incoming` (2), of `ui/links.py`. Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Files: `web/server/tests/test_links_copy_and_incoming.py` (new: `ui/links.py` had no file of this lane's; `test_links.py` is shared by the links lanes, notes 15).

Counts (30): killed 27, standing 0, queued 3, bug 0, still left 0.

Killed: by `test_a_links_copy_shows_its_key_its_items_and_who_unlocked_it_until_it_locks`
(two active links: one with two items, its access key made through the admin's route and
unlocked by Jane with its words, the copies' monotonic clock stubbed (the clock boundary, as
`test_copies.py` does) and moved on ten minutes; the other with one item, no key. Settings ›
Linked Servers read twice: each link's whole copy, the first unlocked by Jane at T0, made by Ada
Admin, its own two items, 3000 seconds until it locks both times (an admin's look is no use of
the copy, S11.9.4); the second empty and locked; `_copy` 11, 12, 15 to 18, 21, 24, 25, 28, 31,
32, 43, 44, 50 to 52, 63, 66, 69 to 71, 73, 75),
`test_a_links_copy_is_shown_while_it_is_active_or_paused` (active and paused have one, pending
and ended none; `_copy` 4, 5) and
`test_what_a_link_brings_in_is_listed_oldest_share_first_naming_its_people` (three shares made
out of date order, read in both row orders (`reverse_unordered_selects`): each whole, the oldest
first; `_incoming` 3). Tried first on a scratch copy (notes 1, 30; the unchanged copy passed, a
broken one failed): these 27 failed, the 3 below passed.

Queued:
- `x__copy__mutmut_13`: equivalent: `for_person=None` for False: `Copies.get` reads it only as a truth value, so neither marks the copy used (as batch 45's `_household` 34).
- `x__copy__mutmut_19`: equivalent: `if link.copyKeyById or True`: with no key's maker, `s.get(User, None)` answers None as the guard does (SQLAlchemy only warns, "fully NULL primary key identity cannot load any object"), as batch 35's 76.
- `x__incoming__mutmut_10`: remove: the `or "[]"` on `LinkedItem.viewers` is never read: the column is NOT NULL and written only as `json.dumps` of a list, as batch 44's `_mine` 7.

Proof: `dongryphon/MoolaKata:48266751707` (attempt 2: the first lost the hosted runner of its job "stats 8 of 12" after 57 minutes, and its failed jobs were run again), success: killed 27, survived 3 (exactly the 3 queued).

Doubts for the coordinator:
- `sizeBytes` is compared with `copies.size` of the same folder (a module of the server, not stubbed), since the encrypted database's size on disk isn't a value the test can state on its own; no survivor of this batch rests on it.

## Batch 48

`links._sent` (21), of `ui/links.py`. Its code is the same at 849031dd and MojoKata main 45edfe7c (notes 25).

Files: `web/server/tests/test_links_copy_and_incoming.py` (batch 47's file; `_directory` keeps the peer's users as remote users through `manage.apply_directory`, `_share` makes a Read share at a set time).

Counts (21): killed 19, standing 0, queued 2, bug 0, still left 0.

Killed: by `test_what_a_link_sends_is_one_entry_per_item_naming_its_live_people_there` (Settings ›
Linked Servers' `outgoing` for one link: Bart, Lisa and Maggie kept from its directory, Maggie
then removed there; Patty on another link; Jane and Bob here. Shares at set times: a deleted
account to Bart first, then Checking to Bart, to Bob and, an hour later, to Lisa with receipts;
Savings to Patty and to Bart later; Maggie's own account to her; a person no one owns, Abe, to
Lisa last. The whole list: Checking once, owned by Jane, shared since Bart's share, naming Bart and
Lisa, with receipts; Savings naming Bart alone, no receipts; Abe with no owner (""); nothing of
Bob's, Patty's, Maggie's or the deleted account; `_sent` 5, 6, 25, 26, 35 to 37, 42 to 46, 49, 63
to 66, 69, 70). Rows are hand-made in one transaction; nothing stubbed. Tried first on a scratch
copy (notes 1, 30, 37; the unchanged copy passed, a broken one failed): these 19 failed, the 2
below passed.

Queued:
- `x__sent__mutmut_41`: remove: the `None` default of `getattr(obj, "ownerId", None)` is never read: every kind `sharing.item` returns (account, portfolio, budget, projection, person, gift plan, giving plan, tax book) has `ownerId`, as batch 35's `shared_items` 37; `obj.ownerId` says the same (serve.py reads it so).
- `x__sent__mutmut_47`: equivalent: `if owner_id or True`: an ownerless person's `s.get(User, None)` answers None as the guard does (SQLAlchemy only warns), as batch 35's 76 and batch 47's `_copy` 19.

Proof: `dongryphon/MoolaKata:48283292432`, success: killed 19, survived 2 (exactly the 2 queued).

Doubts for the coordinator:
- `_sent`'s docstring (via `_outgoing`) says it lists what this server sends, but it lists more than `serve.shared_items` sends: a share with a remote user set inactive (serve takes only `User.active`), and a gift plan for one of that server's own people (never crosses, S7.8.5). Neither is a survivor of this batch (no code to change), so I wrote no test; if the owner reads S11.7's "what flows each way" as exactly what is sent, both are bugs for #839 and an xfail test each would state them.

## Batch 49

`links._out` (20) and `links._problem` (11), of `ui/links.py`. Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25). Also batch 48's doubt, filed as #856 (below).

Files: `web/server/tests/test_links_copy_and_incoming.py` (batch 47's file).

Counts (31): killed 28, standing 1, queued 2, bug 0, still left 0.

Killed: by `test_a_link_shows_its_peer_its_times_its_sync_and_its_people_there_by_name` (four
hand-made links read through Settings › Linked Servers, each whole: an active one with every
field set (peer, household, avatar, address, a real key's fingerprint, version, last answer,
failing since, refusals both ways, a large change's day, bytes and total, broken), its code's
expiry left from its join, and the peer's directory with Lisa, Maggie and Bart, emails and
usernames, then Maggie removed there; an ended one with its end; an invited one whose code
expires tomorrow and a requested one whose spent code would; read in both row orders
(`reverse_unordered_selects`): the people by name, Bart then Lisa; `_out` 3, 17, 19 to 21, 27,
29 to 31, 35, 63, 75 to 79, 83), `test_a_link_code_that_isnt_one_is_refused_at_the_code` (a code
not starting mkl1. and a damaged one: 422 at `code`, in their words; `_problem` 15, 23, 25, 26,
28, 29), `test_an_invitation_with_no_address_to_reach_this_server_is_refused_as_a_whole` (422
`no-address` at no field, in its words; `_problem` 24) and
`test_joining_a_server_that_doesnt_answer_is_refused_as_a_bad_gateway` (a code naming
https://far.test on a network where no server answers (`linkpair.Wire` with none added, the
outside boundary; the guard resolving to a LAN address as `linkpair` does): 502 `unreachable`
at no field, naming the address; `_problem` 8, 10, 12, 13). Tried first on a scratch copy
(notes 1, 30, 37; the unchanged copy passed, a broken one failed): these 28 failed, the 3 below
passed.

Standing:
- `x__out__mutmut_7`: standing: filter: `User.deleted == false()` dropped from the link's people: the admin's session (`db.tx(user=c.id)`) reads users through the User access view, whose admins' part leaves out every deleted user (`NOT x."effectiveDeleted"`); Maggie, removed there, is still left out (the test above).

Queued:
- `x__out__mutmut_92`: remove: `_out`'s `srv=None` default and its `if srv is not None` guards are never used: every caller (`list_links`, `invite`, `join`, `_act`, `accept_certificate`) passes the server, so the copy is always worked out.
- `x__out__mutmut_105`: remove: the same, for `outgoing`.

#856 (batch 48's doubt): `test_a_share_with_a_remote_user_set_inactive_is_not_listed_as_sent` and `test_a_gift_plan_for_the_peers_own_person_is_not_listed_as_sent`, both xfail strict ("mutation bug: ... (#856)"), counted for no survivor: Homer set inactive there, an account shared with him and one with Bart, only Bart's listed; a gift plan for Grandma shared with Bart and one for Bart shared with Lisa, only Grandma's listed. Each fails on today's code for that reason alone (the extra entry), checked before marking.

Proof: `dongryphon/MoolaKata:48289870974`, success: killed 28, survived 3 (exactly the 1 standing and 2 queued).

Doubts for the coordinator:
- `_out` 92, 105: the `srv=None` default reads as a way to show a link without its copy and outgoing list, but nothing calls it so; a direct `_out(s, link)` test would only pin "no server, no copy", which no requirement states, so I queued both `remove:` (notes 3) rather than kill them by such a test.
- `_out` lists a remote user set inactive there among the link's people (no `User.active` filter), as the admin may want to see them; S11.3 says the peer sends only its active users, so such a user is only kept from an earlier directory. Not a survivor; no test pins it either way.
- The join's unreachable test stubs the network (`linkpair.Wire` with no server added), the outside boundary, and sets the guard's resolver to a LAN address as `linkpair.make_server` does; nothing of the server is stubbed.

## Batch 50

`links._act` (15) and `links._copy_problem` (2), of `ui/links.py`. Their code is the same at 849031dd and MojoKata main 45edfe7c (notes 25). Batch 49's rulings: its `remove:` lines stand; an inactive remote user listed among a link's people is right (R3.14).

Files: `web/server/tests/test_links_copy_and_incoming.py`.

Counts (17): killed 17, standing 0, queued 0, bug 0, still left 0.

Killed: by `test_a_change_to_a_link_answers_the_link_with_its_copy_and_what_it_sends` (Lock now on an
active link through Settings › Linked Servers answers the link as the list shows it, its copy
whole; `_act` 29, 32), `test_a_link_gone_by_the_time_a_change_answers_is_not_found` (a direct
call of `_act` with a change that does nothing, for an id never made and a hand-made link put
aside (deleted): 404 `not-found`, "No such link."; `_act` 13, 15 to 26; the check is a second
guard behind each change's own refusal (`manage._get`, `copies._link`), notes 22, so the request
is a stand-in carrying only the server and the caller only its id) and
`test_an_access_key_is_refused_for_a_link_not_there_with_one_or_not_active` (Create the Access
Key through the route: 404 for no link, 409 `key-exists` for one keyed, 422 `link-not-active`
for a pending one, each in its words; `_copy_problem` 9, 14). Tried first on a scratch copy
(notes 1, 30, 37; the unchanged copy passed, a broken one failed): all 17 failed.

Proof: `dongryphon/MoolaKata:48296398632`, success: killed 17, survived 0.

Doubts for the coordinator:
- `_act`'s not-found check is reached by no route today (every change refuses a link not there first), so it is killed by a direct call (notes 22). A link put aside by a join between the change and its answer is the one way a request could reach it.
