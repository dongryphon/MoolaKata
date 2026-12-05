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
