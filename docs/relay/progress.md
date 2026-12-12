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
