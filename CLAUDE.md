## Writing rule (always)

The voice is defined in `docs/prose-voice.md`. This applies to every session, whatever the session
prompt says, unless the prompt explicitly overrides it.

- The course invents no vocabulary: only terms that exist outside the course with the same meaning.
- Every sentence of new or rewritten prose, lesson summaries and glossary definitions follows the voice
  page.
- The voice page's "never does" list is a hard constraint, not style advice.
- Spanish is Peninsular and addresses the reader as "tú".
- EN mirrors the ES structure.

## Subagent models and concurrency

- Writers (question drafting, lesson sentences, esquema rows): sonnet.
- Verifiers (blind checks of keys, citations, style, copies) and any
  re-check: opus. Never haiku for anything that decides a key.
- Coordinator: the session model.
- At most 8 subagents running at once (4 writers, 4 verifiers).
- A writer takes several parts in sequence in one run, reusing its
  loaded context; a verifier takes consecutive batches of 60 the same
  way. Spec, style guide and ofimática index are loaded once per agent
  run, not once per part.
- Progress is written to the ledger after every part, so a window cut
  loses at most one part.
- When the usage window is near its end, no new agents are launched;
  running ones finish their current part, the ledger is written, and
  work waits for the reset.

## Blind check of new text

Every sentence written or changed in a round passes a blind check by a verifier that did not write it, in the
same round. The handoff lists every new or changed sentence that did not get one; zero is expected. Moves and
byte-identical restores need no check.

## Round working material

- Round working material (verifier inputs, drafts, reports, records, pools) lives under `docs/_work/` and `docs/age-verification/`; both are git-ignored and not part of the repo.
- Nothing in tests or build steps may read them, except the AEAT official-exam inputs `docs/age-verification/aeat/r0a` and `aeat/official`, which stay tracked.

## Push readiness (always)

- Work is not finished until the tree passes the push hook. Run `sh .husky/pre-push` from the repo root before reporting
  a task done or proposing a commit. It needs host `npm` (with `frontend/node_modules`) and `uv`.
- Fix every failure it reports, including ones in lines this session did not write if they block the push, and say
  so in the handoff. If it cannot run, say why; never report the work as push-ready without a passing run.
- Run heavy suites one at a time (pytest without xdist, vitest with `--maxWorkers=2`): the host has about 15 GB RAM.
