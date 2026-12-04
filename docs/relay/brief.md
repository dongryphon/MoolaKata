# Relay brief: settling mutation survivors, lane 26

Temporary: `docs/relay/` is deleted before this lane's pull request opens. Read this whole
brief, then `docs/relay/progress.md`, then your batch file. Nothing else from earlier agents.

## Goal

H1.29 (#644), the hardening sweep's mutation round. The round's full run left survivors: changes
to the server's code that no test notices (`docs/mutation-testing.md`; the `mutation` skill,
*Settling a survivor*, read it). Lanes 24 to 27 settle the rest round's survivors of store
(24 to 26) and of importers, auth and keys (27), side by side with lanes 14 to 23; questions
wait for the owner's walk. This lane: store (`moolakata/store/repos/rules.py` to `moolakata/store/views.py`, 9 modules; the area's batches are numbered across lanes 24 to 26), branch `h1-29-lane-26`, proofs on `dongryphon/MoolaKata`.

Batches are whole functions, about 40 survivors each, a function with more being a batch of its
own. Your batch is `docs/relay/batch-N.txt` (one survivor a line: name, module, function, line,
the lines it removed and added) and its bare names in `batch-N.names`. Its first lines name
where its items came from: the rest round's final records, committed at `5f75d441` on `h1-29-rest`
(its worktree `/home/dev/kata/MoolaKata/.claude/worktrees/rest`, records in
`docs/hardening/mutation/`). The head of `h1-29-lane-26` is main 242f5840, where every module of your
batches has the same code as at `5f75d441` (checked file by file); the survivors and baselines on
the branch itself are older, so read the records, `dropped` included, in the rest worktree.

## The rule

For each survivor exactly one outcome:

1. **killed**: a fast test now catches it, shown by the batch's proof (below).
2. **standing**: one of the three kinds `docs/mutation-testing.md` (*Each survivor*) settles the
   same way every time, applied as written there: an access check restating the session's
   scoping (tested with an unscoped session: then it is **killed**), a filter the access view
   also applies (kept, listed as an **equivalent**: name it with "standing: filter"), code run only
   at import (its result tested, the code marked `# pragma: no mutate` with the reason on the
   line above: the only mark you may add).
3. **queued**: anything that is the owner's to decide, changing nothing for it: removing code
   (a line never reached, a parameter never read, a guard restating another), making a data
   shape impossible, any other mark, an equivalent (no output can differ) left unmarked, a test
   that would be slow (over about a second), a function reached only through a started process.
   One line each saying why, with the kind in front (`remove:`, `shape:`, `mark:`, `equivalent:`,
   `slow:`, `process:`).
4. **bug**: the survivor shows the code gives a wrong answer. Change no code. Write the test that
   states the right answer, marked `@pytest.mark.xfail(strict=True, reason="mutation bug: <what>")`
   so it fails on the code as it is, and queue it as `bug:` with what's wrong and the test's name.
   The coordinator files the issue.
5. **still left**: a test was written and the proof still shows it surviving, or you couldn't
   find a test in reason: one line each with why.

Hints:

- One test per rule, not per survivor: a test asserting a function's whole result (a table, a
  refusal's code and text, every field of a record) often kills dozens. Name tests for the rule
  they pin.
- Data that tells the change apart: a value exactly on a bound, two parts of different sizes, a
  rounding remainder, an empty and a one-item list, None beside a value.
- Survivors in log lines' or messages' wording: assert the text where the text is behaviour (an
  error a user sees, a refusal's message); for log or debug text nobody reads, queue it as
  `equivalent:` ("log text") rather than pinning wording.
- Try a test against one change before the proof on a scratch copy of the module (coordinator's
  notes, item 1): `web/dev.sh mutate check` needs a local run first, so don't use it.
- A survivor whose function is in `dropped` of its area's `baseline-<area>.json` in the rest
  worktree (`.claude/worktrees/rest/docs/hardening/mutation/`) may be a dropped test's to catch:
  try that test against the change before writing a new one.

## What you may change

- **Only** this lane's test files under `web/server/tests/` (*Test files*, below), `docs/relay/progress.md`,
  and, for the standing import-time kind only, a `# pragma: no mutate` mark with its reason
  comment in `web/server/src/`. Nothing else in `src/`, not even for a moment to try something.
- Keep the project's test conventions (`web/server/tests/conftest.py`, its fixtures and worlds;
  CLAUDE.md, *Code comments*): fast, isolated, no hard waits or sleeps, plain values where the
  code allows, comments saying why and citing requirement ids where a rule comes from one.
- No new dependencies, no change to `mutation.toml`, workflows, the records or the survivors.

## Test files

Lanes 14 to 27 run side by side, so their branches merge cleanly only if no two add to the same
test file. A lane adds tests only to files of its own:

- lane 24 (store `access_views.py`): `test_leaks.py`;
- lane 25 (store `commit_checks.py` to `reencrypt.py`): `test_store_edges.py`, `test_store_cli.py`, `test_data_version.py`;
- lane 26 (store `repos/rules.py` to `views.py`): `test_store.py`, `test_schema_check.py`, `test_rules.py`;
- lane 27 (importers' `parsed.py`, auth and keys): `test_importers.py`, `test_statements.py`, `test_auth_edges.py`, `test_users.py`, `test_users_edges.py`, `test_tokens.py`, `test_twostep.py`, `test_keys.py`, `test_keys_edges.py`, `test_unlock.py`;

Yours: `test_store.py`, `test_schema_check.py`, `test_rules.py`. No lane adds to `test_core.py`, `test_small_edges.py`,
`test_tokens_edges.py` or `test_watchlist_quotes.py` (shared), nor to a file of lanes 14 to 23:
`test_access.py` is lane 14's, `test_copies.py` lane 18's, `test_sharing.py` and
`test_settings_routes.py` lane 22's, and ledger's and taxes' files (`test_ledger_imports.py`,
`test_filed_years.py`) lane 23's. Where no file of your own fits, make
`test_<module>_<rule>.py` (for example `test_access_views_households.py`), for your own modules
only.

## Checks before you commit (all must pass)

1. Each touched test file run whole:
   `cd web/server && ../dev.sh uv run --frozen pytest -q -n 2 <files>` (never more
   than 2 workers: the machine is shared).
2. No duplicate top-level test names in a touched file:
   `grep -hoE '^(async )?def test_\w+' <file> | sort | uniq -d` prints nothing.
3. `cd web/server && ../dev.sh uv run --frozen ruff format <files> && ../dev.sh uv run --frozen ruff check <files>`;
   if it reformats, run 1 again.
4. **The proof**, the batch's own check, in CI: commit your tests (step 1 below), then push the
   branch to the lane's proof repository and run the proof helper, as a background command
   whose own completion you wait for (never a loop over the process list):
   ```sh
   git push git@github.com:dongryphon/MoolaKata.git HEAD:h1-29-lane-26        # -c protocol.version=0 if it hangs; fast-forward only, never force
   python3 /tmp/claude-1000/-home-dev-kata-MoolaKata/0b56cdc9-27c1-47be-b3ed-eb9c4ac1977f/scratchpad/lanes/prove.py dongryphon/MoolaKata h1-29-lane-26 docs/relay/batch-N.names
   ```
   It takes 30 to 60 minutes (CI's test map and mutmut's setup) and prints each change's outcome
   and the counts. Every survivor you count **killed** must show killed (or timeout). If some you
   expected to kill still survive, you may add tests and prove once more; after that they are
   **still left**. If the run fails (not the outcomes: the run), report it with the run's id and
   stop.

## Commit and report

1. Commit on `h1-29-lane-26` (never another branch, never amend or rebase, never push anywhere but
   `dongryphon/MoolaKata` `h1-29-lane-26` as above), with only your files. Message: the rule the tests pin, as it is
   now (e.g. "A wedding plan's date is its person's wedding, and none without a person"), then a
   blank line, `H1.29 (#644), lane 26 batch N`, a blank line, and
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Let git sign it (never set user.*,
   never --no-gpg-sign or commit.gpgsign=false); if signing fails, stop and report.
2. Append to `docs/relay/progress.md`, under `## Batch N`: the files you touched; the counts
   (killed, standing, queued, bug, still left; they sum to the batch's size); each standing,
   queued, bug and still-left item's name and its one line; the proof's run (`dongryphon/MoolaKata:<id>`) and its
   counts; then your doubts for the coordinator. Commit that too (same message style, subject
   "Lane 26 batch N: progress"), and push it to `dongryphon/MoolaKata` `h1-29-lane-26`.
3. Your final message to the coordinator: the commit hashes, the counts, the proof run, the
   doubts. Short; the progress file holds the detail.

The machine is shared. Leave no process running when you finish.
