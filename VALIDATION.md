# Validation record

## 0.8.0 memory folder modernization, December 21, 2026

At candidate revision `e9b4f1d83747ccef7d68448e14fb47a120ee2317`, the local
Python 3.13.15 product suite collected 656 tests, passed 635, and skipped 21
platform or environment-specific cases. The pinned optional MCP SDK was installed
in the test environment. Toolkit tests passed 59, doctor tests passed seven,
and the 12 generated Mermaid blocks matched the editable files.

The exact 0.7.2 package created a fictional default-state memory folder with two
revisions. The candidate's normal setup and repeated setup retained exact Markdown,
manifest, history and private binding bytes, event hashes, and the legacy state
locator. A separate isolated macOS launchd trial installed both verified packages,
retired the older managed service, moved its private capture and standard state,
verified healthy canonical capture and launcher versions, and removed the test
service. A real process-exit test and interruption, conflict, concurrent-writer,
read-only, incomplete-history and global-source revocation fixtures passed. No
production memory folder was enrolled or used as a test source.

### Measured local synthetic workloads

Nine alternating baseline and candidate trials on macOS/Python 3.13.15, with
100 fictional notes per folder, used the identical setup, sync, edit and retrieval
operations. The raw [paired results](benchmarks/memory_folder_pair_results_0.8.0.json)
include exact package hashes, p50/p95 wall time, CPU time, peak RSS and OS-reported
block I/O. Block counters were zero on this cached local workload, so physical
storage throughput is unmeasured. The test asserts event counts and current source
text for each run. Global search is a new workload over three 100-note folders.

| Workload | 0.7.2 median ms | Candidate median ms | Change |
| --- | ---: | ---: | ---: |
| Startup | 155.39 | 157.60 | +1.4% |
| Cold setup | 331.79 | 270.40 | -18.5% |
| Warm setup | 259.40 | 229.24 | -11.6% |
| Warm sync | 220.56 | 205.97 | -6.6% |
| Full sync | 256.35 | 226.95 | -11.5% |
| Incremental capture | 224.10 | 209.34 | -6.6% |
| Cold exact index | 197.01 | 192.25 | -2.4% |
| Warm exact | 158.08 | 158.76 | +0.4% |
| Full hybrid refresh | 188.46 | 185.30 | -1.7% |
| Warm hybrid | 160.16 | 163.85 | +2.3% |

Absolute global search median times were 261.02 ms cold exact, 169.69 ms warm
exact and 176.43 ms hybrid. All 13 historical synthetic recall cases matched the
expected source and answer checks, including edit and deletion freshness. The
package's source/path safety checks remain in place. These measurements apply to
the stated fixture and revision; hosted indexes, physical mobile clients and
provider delivery are outside this local measurement.

Exact clean source and the full distribution also passed a recursive private
reference/credential-shaped-string review. See the final release checks and
public GitHub CI for the distributed revision. A coordinated provider upgrade
requires older writers to be stopped, and formats 1/2 retain explicit backed-up
workflow conversion.

## 0.7.1 documentation and skills patch, October 17, 2026

- README and setup prompt were reviewed against the actual CLI and storage
  contracts. The reference graph, causal history graph, profile retrieval scope,
  native reads, optional MCP and remote-service limits are described separately.
- Focused product CLI, release, knowledge graph, graph CLI and official-SDK checks:
  82 tests collected, 81 passed and one platform/fixture skip. After final guidance
  and diagram refinements, all seven release tests passed again.
- Synthetic packaged examples passed new team/personal/custom-project setup,
  identity/instruction preservation on resume, capture history containing the
  exact fixture text, recall/hash-checked expansion, full authored context with
  a stop condition, and explicit graph links without source writes.
- Independent skill forward review covered known-note native reads, heading-only
  hits needing expansion, complete indexed fictional evidence with live-source
  checking false, and reset-safe bootstrap. The review found and corrected the
  missing verified source-kit acquisition step for helper installers.
- Both skill structural validators passed. All 12 generated diagram blocks match
  their editable sources. Three changed Mermaid figures rendered with pinned
  CLI 11.17.0 and were visually inspected; SVG exports are retained. Relative-link,
  disclosure and whitespace checks passed. These checks do not certify provider
  delivery, native-device performance or answer quality.
- Fresh cross-platform CI and exact clean merged-source release/readback remain
  publication gates at this source checkpoint. Runtime behavior is unchanged;
  the patch version distributes updated bundled guidance and diagrams.


## 0.7.0 final local checks, October 17, 2026

- Final affected suite: 19 passed (12 official-SDK MCP tests and seven release
  tests). Actual stdio initialization advertises the approved light/dark icons;
  exact-source releases include checked artwork, its manifest and reproducible ZIPs.
- The resumed broad run collected 632 tests before final fixture edits. It ended
  with 609 passed, 21 skipped and two release-fixture failures because its loaded
  fixture list omitted the newly required branding manifest. The final seven
  release tests above use the corrected fixture list and passed. Fresh clean-source
  CI is still required; this is not a claim of a passing final broad local run.
- Enlarged artwork exposed opposing stdin/stdout pipe writers during batched Git
  object reads. A temporary binary input file removes that deadlock while retaining
  exact object IDs, ordered byte parsing and clean-source verification. The affected
  release suite and independent review passed without increasing test timeouts.
- Independent review passed 27 MCP/context checks and all 23 artwork plus three
  editable-source hashes; disclosure/path and documentation checks found no issue.
  Ten generated Mermaid blocks and whitespace checks passed.

## 0.7.0 cross-device release candidate, October 16, 2026

Source: isolated reviewed publication branch based on the 0.6.0 main tree, with
only source-preserving receipts, authored packets, optional local MCP, policy,
skill, test, documentation and packaging changes. Unfinished Hindsight runtime
adapter work and all private connector/account bindings are excluded.

- Initial combined candidate acceptance: 61 tests passed (official SDK, receipts,
  context packet and product CLI). The optional MCP component independently passed
  12 tests including actual SDK stdio round trips and complete escaped result caps.
- Workspace toolkit: 58 passed; doctor: seven passed. Ten generated diagram blocks
  passed. Independent review found a UTF-8 fixture portability issue and stale
  current installation links, both corrected before publication. Relevant final
  checks, full regression and CI are pending at this candidate checkpoint.
- Runtime/skill guidance now prohibits routine cloud app, upload queue, status
  polling, force-sync and restart checks. Normal local saves use native readback;
  no-local-mirror remote source access and explicit delivery/write verification
  remain distinct permitted tasks. This is agent guidance, not a claim to control
  every external host's behavior.

[Optimization goal and measured limits](docs/CROSS-DEVICE-OPTIMIZATION.md) records
the cost-share ceiling and the remote compact slice's 4.8% observed reference-token
reduction. The 20% engineering target was not met on that fixture. No total-task,
model-answer, billing, real-vault or native phone/iPad gain is established. Local
MCP uses the tested optional 1.30.0 maintenance SDK; the ordinary runtime remains
stdlib-only. The private connector's 68-test/build/typecheck result is separate
from the publicly shipped core and does not establish deployment.


## Progressive authored context, local development candidate 2026-10-16

[Source map](docs/READINESS.md#progressive-context-selective-assimilation-development-candidate-2026-10-16),
[contract and limits](docs/PROGRESSIVE-CONTEXT.md), and
[reproducible comparison](benchmarks/context_packet_pair.py) with
[dated synthetic output](benchmarks/context_packet_pair_result_20261016.json).

- Broad product discovery: 641 tests, 620 passed and 21 skipped, no failures.
  That collection preceded one final comment-boundary regression and refinement;
  all 15 final context cases and the final clean-package acceptance below passed
  afterward. This distinction preserves exact tested revisions/counts.
- Final clean candidate: 62 context/receipt/exact/hybrid checks passed. The
  unrelated development Hindsight guard case is intentionally excluded because
  this clean package does not include that adapter. Existing retrieval/receipt
  development regression: 48 passed. The final five release-fixture checks also
  passed, including context-packet execution from its generated source package.
  Generated diagram/whitespace checks passed.
- Tests cover complete nested sections with final stop conditions, fake headings
  in fenced code/comments/raw HTML, duplicates, missing/empty/private/nested/link
  denial, Unicode/CRLF source hashes, no source/cache writes, deadlines, atomic
  budgets, exact repeats, changed sources and resets. Independent review found
  and helped correct an initial collision with legacy coordinator `context` and
  a comment-stripping boundary bug. New `context-packet` preserves the old command.
- Actual installed-command checks passed complete/repeat/reset delivery, final
  stop retention, whole-packet budget refusal and legacy context help. An existing
  selected project returned all three complete authored sources with current
  hashes. This is scoped local readback, not exhaustive vault or remote receipt.

Installed package SHA-256:
`30aa5c2367b4f504bf5465d5347b77ed1556ec57ae6afa4bb41830c72773d1e9`.
It is a reviewed development overlay on the previous clean receipt candidate,
with only CLI registration, atomic receipt fitting and the new context module
changed. Unrelated Hindsight work remains excluded. Both local command aliases
were updated with previous launchers/runtimes retained. Project-specific capture
jobs, bindings, identities, histories and provider settings were not changed.
No public release, commit, push or hosted rollout occurred.

The same-fact synthetic bootstrap comparison returned 533 reference tokens for
one first-read/reset packet versus 606 for three source-linked show calls (12.0%
fewer), and 505 versus 606 for a repeat (16.7% fewer). Existing receipt queries
used 761/749/761/811 across first/repeat/reset/edit; the packet used
533/505/533/581. All required rare facts, negations, correction/contradiction,
ownership, pending work and stop condition remained available in every arm.
Counts include logical CLI inputs and actual JSON stdout, with warm routing;
show receives exact hashes/ranges without discovery cost. Harness/host envelopes,
index preparation and full conversation/model costs are excluded. Native targeted
content alone is only 84 reference tokens before its tool inputs/wrappers, so
these results do not establish a universal or real-task savings claim. No broad
default change or additional query cache/provenance engine is justified.


## Scion-inspired evidence receipts, local development candidate 2026-10-16

Source-to-target map: [readiness](docs/READINESS.md#scion-selective-assimilation-development-candidate-2026-10-16).
Usage, measured scope and removal: [evidence receipts](docs/EVIDENCE-RECEIPTS.md).

- Initial broad product discovery: 627 tests, 605 passed, 21 skipped, one failure.
  The release fixture copied tracked source but omitted the new untracked receipt
  module, causing ImportError in its generated package. Added the new runtime,
  test and documentation files to the fixture's existing explicit development-
  prerequisite list. All five affected release tests then passed. The full suite
  was not rerun after that fixture-only repair.
- Final 128-bit receipt revision: all 11 packaged receipt tests and all 47 combined
  receipt/exact/hybrid checks against the clean local package passed. One
  Hindsight-only development guard test is excluded from the latter because the
  clean baseline has no Hindsight strategy. Independent implementation review
  found no blocker. Default output, live source edits, different spans, local-root
  scope, missing/excluded notes, reset behavior, dates, invalid receipts and full
  envelope budgets are covered. The initial 256-bit implementation's tests are
  not substituted for this final affected verification.
- Existing workspace toolkit: 58 passed; doctor: seven passed. Ten generated
  diagram blocks and git diff whitespace checks passed. System Python was first
  rejected by the product's >=3.11 gate, then tests used Python 3.13. Toolkit
  checks used the existing development environment with PyYAML; no dependency
  was added to the runtime.
- Installed local CLI acceptance passed synthetic full/repeat delivery, exact
  show, default output and edit invalidation. A current selected project passed
  hash-checked show, bounded hybrid recall and exact-repeat omission. The latter
  still reports incomplete coverage. An initial new-note query returned a
  changed-read error and then no hits; no broad refresh or provider investigation
  was used to force a result. This is not exhaustive vault acceptance.

The clean local artifact is based on `a542e0d0f04bb2e9bc768f77ab0b3ce07f17393a`
plus the independently reviewed receipt module and three integration files. Its
SHA-256 is `ccac81d155c6469674366720225ff4e9e63c164a409ca40d6fe14f2a3e5362b3`.
It was compared against the prior installed package: only four runtime members
and BUILD metadata differ. BUILD explicitly labels a dirty development overlay.
Unrelated pending Hindsight code is excluded. Both local command aliases point
to this immutable package; previous runtimes/launchers are retained for rollback.
Project-specific capture jobs and bindings were not changed. This is a local
installation, not a committed source release, CI run, hosted connector rollout,
provider-delivery check or cross-device acceptance.

On two synthetic warm-cache calls, counting first-delivery metadata and added
receipt arguments, a 2,559-character passage used 39.2% fewer serialized bytes and
25.0% fewer `o200k_base` reference tokens. A 767-character passage saved only
3.8% reference tokens. The first 256-bit design increased two-call reference
usage by 8.8% on a smaller fixture, motivating the 128-bit locator. Receipt
strings can slightly change tokenization across roots. These observations do not
establish actual hosted-model usage, billing, task-answer quality, whole-vault
performance or context-window expansion. Short/one-off passages can cost more;
use remains explicit and context-local.


## Local two-vault rollout, 2026-10-02

The user authorized live local installation after selective assimilation. Real
cloud-backed acceptance exposed broad-scan timeouts, stalled candidate reads and
frequency-heavy archive ranking. Warm hybrid routing now reads private-index
candidates first, caps individual source validation/reads at 0.15 seconds, total
reading at three seconds and pending timed-out readers at three. Checked partial
results remain usable. Warm graph paths require canonical Wiki/Raw/Output root
prefixes; relative/basename links wait for full inventory. Exact current-note title
routing preserves a compact body-evidence span before archival references, while
all spans/hashes/date filters and post-fit deduplication stay enforced.

The broader warm-routing product regression collected 572 tests with 21 skips and
zero failures. After subsequent read/link/ranking refinements, final affected
packaged acceptance passed 36 tests; independent synthetic review verified body
content at max-hits1, duplicate suppression, current sources, date filters and
root semantics. This distinguishes broad regression from the later targeted checks.
The v2 paired corpus uses explicit project-root links for warm graph semantics;
corpus/case hashes expose that deliberate fixture revision. It is not a benchmark
against Hindsight itself or model-token measurement.

Both locally configured vaults passed installed hybrid recall and hash-checked
show. Updated selected docs were read back and matched current local capture
baselines. Shared commands and existing capture jobs point to the same immutable
reviewed dirty-source build, with prior runtime versions retained. Private local
receipts contain actual digest/config/coverage evidence; no account-specific vault
content or absolute provider paths are copied here. Full-vault capture remains
partial for unrelated unavailable/provider-delayed sources. Mixed-OS CI, independent
recipient delivery, hosted service rollout and a public release were not performed.

## Hindsight-inspired hybrid recall development candidate, 2026-10-02

Base source: `a0f512847fd32b2bbd5d0222625de5c85d8e97d4`, locally modified and
uncommitted. This evidence describes the development checkout, not released v0.5.2.
The selective [source-to-target map](docs/READINESS.md#hindsight-selective-assimilation-development-candidate-2026-10-02)
records inspected Hindsight source and reuse/license boundaries.

On macOS with Python 3.13:

- Full `product/tests` run: 568 collected, 547 passed, 21 skipped, zero failures.
  Two additional boundary fixtures were added while that discovery run was already
  active; the final dedicated hybrid suite passed all 13 cases afterward.
- Existing and new retrieval acceptance initially passed 28 combined tests; final
  hybrid acceptance verifies current/deleted excerpts, source hashes, loose-query
  recall, explicit links, unavailable duplicate basenames, unsafe paths, private/
  nested scope, Raw/Output opt-in, ISO dates including linked-neighbor filters,
  maintenance-stamp exclusion, output budgets, fallback and deadlines.
- Existing workspace toolkit: 58 passed; doctor: 7 passed. The initial system Python
  invocation was rejected by the >=3.11 runtime gate; corrected to Python 3.13.
  The separate workspace toolkit first lacked PyYAML, then passed in a disposable
  venv with the existing development requirement. No runtime dependency was added.
- Ten generated Markdown diagram blocks, relative documentation target existence
  (46 before the result link was added) and `git diff --check` passed.
- A final dirty-source development zipapp passed packaged `version`, hybrid `recall`
  and current-hash `show` against synthetic fixtures. The build records the base
  revision and `source_dirty=true`; it is not a clean-source release.
- [Eight paired synthetic cases](benchmarks/HINDSIGHT-ASSIMILATION-RESULTS.json):
  frozen baseline exact 6/8, candidate exact 6/8, candidate hybrid 8/8, with unchanged
  original Markdown and exact-span/source-hash validation. Corpus, case and package
  hashes are recorded. Gains are the loose-query and linked-answer cases.
- Independent read-only review and separate CLI probes found no actionable defect
  in date/scope/ambiguity/freshness/fusion/budget handling.

This is bounded local synthetic evidence. Cross-platform CI, live Vault speed,
provider delivery, model-token savings and generated-answer accuracy were not tested.
The implementation contains no semantic embeddings, LLM extraction, consolidation
or Hindsight reflection service. No installed-runtime replacement, push or release
was performed. Exact search remains the default.

## 0.3.0 evidence boundary

The first candidate `d440e87` was withheld after Windows CI exposed incompatible
path-stat versus descriptor-stat timestamp semantics and text-mode newline
translation in migration backups. These are runtime portability issues, not skipped
acceptance gates. The corrected implementation retains same-API stability and file
identity checks, uses binary reads/copies, and adds direct regressions. Final
cross-platform results must refer to the corrected source, not this failed candidate.

Verified locally on 2026-09-10: the full Python 3.13 product suite collected
449 tests, with 429 passed and 20 platform-specific skips. All 36 focused folder
engine cases passed on both Python 3.12 and 3.13 without skips. Seven packaged CLI
cases cover the direct default, separate-device setup, read-only refusal and
recoverable migration, including refusal of a changed recovery archive. Three
packaged process-recovery tests exercise multiple real initialization/attach exits.
Independent probes verified protected-subtree exclusion, read-only evacuation
recovery, migration interruption and backup tamper refusal. A separate skill
forward test executed 15 real CLI calls with synthetic local copies and no
coordinator or approval operations. Those development-package checks do not claim
an anonymously downloaded final release until its separate verification is recorded.

Actual Mac filesystem probes also passed eight packaged operations each in
Google Drive, OneDrive and iCloud local folders, preserving synthetic siblings,
settings and exact note bytes. These 24 calls exercised local filesystem behavior
only; they did not verify server readback, another device or provider delivery.
No local Nextcloud route was available.

Four Mermaid diagrams passed real Mermaid CLI 11.17.0 rendering, visual inspection,
SVG/XML accessibility and link checks. The renderer and editable sources are
version-controlled; figure rendering is not provider acceptance evidence.
Three-OS CI and final release asset verification are recorded separately for their
exact source revision. No live account-backed provider or independent-person
receipt is asserted by these local results.

The current default is direct-folder editing with portable history. Its checks must
cover direct-save capture, offline branches, compatible reconciliation, unresolved
conflicts, provider-copy preservation, explicit deletion/rename, read-only behavior
and interrupted recovery. No mandatory integrator or hidden acceptance loop is
part of the target. See [the folder contract](product/FOLDER-CONTRACT.md).

The historical results below were recorded for earlier toolkit/coordinator releases.
They are preserved as evidence for those versions, not relabeled as folder-mode
provider passes. Current local source/package tests and actual independent-provider
readback must be distinguished when recording release validation. Official provider
documentation, installed clients, directory presence and zero/nonzero configured
remotes are environmental facts; none is proof that project bytes reached another
recipient. [Provider guidance](docs/PROVIDERS.md) records the current researched scope.


## Normal 0.2.0 release validation, 2026-09-08

The normal release replaces mandatory alpha onboarding with `setup PROJECT` and a
three-step agent prompt. Local setup, owner-issued HTTPS membership and provider
delivery are separately reported. Publishing this version does not complete all
retained V1 requirements.

Nineteen packaged onboarding cases passed on Python 3.12 and 3.13 without skips.
They cover default private state, selected-subfolder byte preservation, repeated
setup retaining identity/history, recovery after actual subprocess exit, restoring
generated files from the original intent, schema-2 configuration preservation,
own-member joining, explicit conflict refusal and actionable partial receipts.
The missing-established-authority regression refuses recreation of revision zero.
Private credential/runtime files are excluded from new imports and untracked client
scans; this does not silently rewrite already accepted history.

Independent packaged probes found and verified corrections for `.env`, agent
history, hidden Markdown, member tokens, connection settings and virtual-environment
symlinks. Original private bytes remain untouched and absent from generated authority,
setup snapshots, drafts and backups. This name-based exclusion is not a general
secret detector for arbitrary user-authored notes.

The integrated macOS Python 3.13 run collected 387 tests: 367 passed and twenty
platform-specific cases skipped. An earlier run retained an obsolete expectation
that credentials were imported; that fixture now verifies the intended exclusion.
Cross-platform CI executes the frozen source separately before release publication.

The first normal candidate at `5ab2eaf` remained unpublished after both Windows
jobs found a test-only LF/CRLF comparison in the own-member join fixture. Authenticated
joining and resuming had succeeded; token reading explicitly accepts surrounding
whitespace. The corrected test forces CRLF on every OS, verifies unchanged issued
input and equal normalized membership, and keeps the distinct-owner check. All
nineteen corrected onboarding cases passed locally; the corrected commit requires
its own cross-platform CI before publication.

The release includes the versioned `rehearse_team.py` path: normal owner setup,
missing-connection recovery, actual verified loopback TLS, a separately issued
member joining with `setup`, accepted revision receipt and handoff, and preservation
of offline recipient edits on rerun. Exact final-package and cross-platform results
belong to that source revision's CI and release notes. Synthetic recipients do not
establish independent-person onboarding, installation on a Python-free physical
device, live provider delivery or sustained hosting.

## Migration-preparation correction, 2026-09-08

The published alpha.1 assets remain immutable at c1eb231. Running that baseline
against an isolated fixture reproduced a false unresolved alias and missing
Markdown/anchor diagnostics. The development correction uses the same bounded
graph analyser as the product graph command, with an additive `link_analysis`
result and the original narrow wikilink projection retained for compatibility.
It reports valid alias resolution with the existing Obsidian portability warning.

An independent reviewer reproduced a second issue in the initial correction:
an attachment arriving during analysis could resolve in the graph but be absent
from the migration inventory. Both referenced and unreferenced actual file-arrival
cases now refuse the plan, preserve the arriving bytes and create no destination.
File identity and graph-content comparisons reject observed changes. These checks
are not a filesystem lock against hostile concurrent replacement.

Five added regression cases cover Markdown/aliases/anchors/ambiguity, private and
external reference redaction plus invalid UTF-8, explicit graph-limit failure,
changed note bytes and arriving attachments. The private-reference case also
requires credential directories and notes to be pruned before traversal/reading.
Local package execution verified the new diagnostics inside a selected-subfolder
fixture while preserving all existing bytes. No live vault or backup drive was used.
The correction at `0294259` passed [all fourteen CI jobs](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34264997523).
Each product job collected 366 cases: Windows 362 passed/four skipped, macOS
346/twenty, Ubuntu 344/twenty-two, on Python 3.11 and 3.13. All five added regressions
ran on every product job. These results validate that correction, not later changes.

## Historical alpha release scope, 2026-09-08

The public `v0.2.0-alpha.1` candidate is an experimental release. Publication no
longer waits for every stable-V1 gate; all TEAM/COORD/GRAPH requirements remain
tracked in [READINESS.md](docs/READINESS.md). Dated entries below record historical
checkpoints, including failed and withheld candidates. Their old private/public
status does not override this current release scope. Final artifact validation is
recorded with its exact revision and hashes in the GitHub prerelease.

At source `bdf8f54`, [the twelve-job matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34250200466)
passed. Each product job collected 356 tests: Windows 352 passed/four skipped,
macOS 336 passed/twenty skipped, Ubuntu 334 passed/twenty-two skipped. Both Windows
runtimes executed actual junction regressions. Every product job also passed the
57-call coordination and 20-call graph rename rehearsals. The matching
[four-job same-project HTTPS rehearsal](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34250215586)
passed 438 calls, including four expected refusals, with matching accepted files
and preserved private fixture bytes across all three OS runners. These are actual
OS runners executing automated participants, not independent users.

A separate real Mac/Linux trial used reasoning agents, distinct membership sessions,
source-conflict review and an explicit handoff. A second round held two original
base-5 proposals pending before integration; both outputs survived at revisions
6 and 7. Repeat submission and acceptance created no extra revisions. All five
assignments completed, and the two participating clients matched all ten accepted
files at revision 7. Both actors represented one human. Recorded author intervals
overlapped without a cross-host clock-error measurement.

A copy of the Linux-origin revision-5 backup was actually restored on an isolated
Mac HTTPS coordinator. Six historical snapshots, five original proposals, three
assignments, a conflict, 69 events and eight files matched; a fresh client then
accepted/completed a new write. The live authority was unchanged. The later
revision-7 backup passed transfer/hash/SQLite checks but was not separately restored.
An independent agent inspected the saved trial databases and file bytes. Raw
operational records, identities, endpoints, credentials and databases are retained
privately and are not release assets. Reproducible automated evidence is provided
by the source tests, rehearsal scripts and linked CI runs.

The five-scenario release fault rehearsal also passed against that exact base
package on macOS Python 3.13.15. It exercises barrier-released same-file HTTPS
acceptance, an actual stopped endpoint with offline draft/reconnect and external
filesystem edits/deletion, delivered-response discard and accepted-operation replay,
process kill during materialization with post-crash edits, and process kill before
acceptance commit with a real SQLite spilled rollback journal. Original drafts and
private sentinels survive; the authority recovers its full prior logical checkpoint.
Two proposals in the acceptance race use one legitimate worker lease and concurrent
integrator requests, not two simultaneously authorized owners. Successful acceptance
retry preserves logical state except its monotonic clock; repeated conflicted
acceptance may append an audit event. The response-loss probe discards an already
delivered response and does not claim measured network packet loss. Hooks instrument
only exact packaged code in disposable children. The new reproducible
`scripts/rehearse_release_faults.py` is run separately against final release source.

Release preparation exposed an ignored-input packaging gap before publication:
`.env` or `.DS_Store` inside a skill could enter a general source-built package
without changing ordinary Git status. The alpha release builder now reads exact
committed blobs and checks working bytes directly, including hidden index changes.
The development builder excludes ignored inputs while retaining legitimate new
work with a dirty label. Regression tests use disposable Git repositories to check
ignored sentinel exclusion, hidden-change refusal, complete source/provenance/hash
readback, same-environment repeatability and output preservation. Their completed
results are recorded with the final release and CI below; no leak was observed.

At pre-Windows-correction candidate `46b6341`, local Python 3.13 validation
collected **361 tests: 341 passed and 20
Windows-only cases skipped**, in 91.993 seconds. The five release-build regressions
also passed on Python 3.12 and 3.13, including eight hidden-index change combinations;
23 existing packaged CLI tests passed separately. Source packaging, documentation,
and isolated fault checks do not establish external-provider or independent-user
acceptance. Final commit CI and exact asset checks are linked from the prerelease.

Physical Windows onboarding, independent-human operation, actual cloud-storage
provider receipt/recovery, long-running hosting and production-scale capacity are
unverified. Local fixture delivery and coordinator transport are separate claims.
No live production-vault migration has been performed.

## Alpha candidate Windows correction, 2026-09-08

Candidate `46b6341` is withheld. Its final [CI matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34261825753)
exposed a legacy toolkit setup bug on both Windows runtimes: text-mode copying
changed the trusted LF tracker asset to CRLF, which the strict byte-integrity check
correctly rejected. Earlier platform-dependent Git checkout endings masked it.
The source asset now stays bytes through preflight and installation. Existing
newline-only drift still requires an explicit reviewed managed upgrade; validation
was not relaxed. New regressions exercise LF, CRLF, mixed endings, Unicode and
no-final-newline content, exact setup retry and read-only audit. All 58 toolkit
tests passed locally on Python 3.9 and 3.13; all 23 packaged CLI tests passed on
3.13. An independent reviewer repeated the three affected tests successfully.
Fresh Windows CI is required for the corrected release commit.

The same matrix also caught a test-fixture mistake: once its own test file was
committed, the complete-source archive legitimately contained the hardcoded fake
secret marker in that test's source. A fresh per-run marker now tests ignored-data
exclusion without matching the test itself. Recursive archive/byte checks remain
strict. All five release-builder tests passed after correction, independently
repeated. This was a false-positive test assertion, not observed credential leakage.

The withheld candidate's separate [schema-2 HTTPS run](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34261863973)
passed all four jobs, and its five fault scenarios passed on both the Mac and the
actual Brev Linux machine. Those successes do not override the Windows setup issue.
Its private artifacts were retained and were not published. The final prerelease
must identify the corrected source, new asset hashes and completed new CI runs.

## Requirement audit: selected import and factual conflict routing, 2026-09-08

The post-8b33a8e audit reproduced two further gaps. Packaged `init --include Note.md`
replaced existing root instructions/home with generated defaults even though their
original bytes were recoverable in private backups. A schema-2 factual conflict
recorded its responsible owner but notified only the producer/integrator, omitting
a distinct reviewer. Historical green checks did not cover these cases.

Setup now imports existing root AGENTS/Home/README with their actual portable
filenames and exact bytes, and generates only missing foundation documents.
Other explicitly excluded notes remain unchanged outside authority. Packaged
regressions cover seven existing-document combinations, exact retries, real
after-intent interruption with later edits, and invalid/oversize/linked documents.
On each local Python 3.13 and 3.12 run the setup/team/path group collected 55 tests:
42 passed and 13 Windows-only junction cases skipped. Independent review repeated
the original preservation scenario against the corrected source and passed it.

Conflict notices now include the persisted conflict IDs/status and the responsible
semantic reviewers, using existing recipient deduplication and the transaction.
The regression failed with zero owner notices before the fix. It now verifies
distinct owner receipt, one producer/integrator receipt, unrelated-owner isolation,
unchanged accepted knowledge, reopened inbox consumption and idempotent acknowledgement.
Failure injected after real inbox writes rolls back notices, conflicts and events.
All 47 coordination tests passed on each local Python 3.13/3.12 run, including the
existing process-crash checks. The fixture's first acknowledgement assertion was
corrected to compare inbox/events rather than the intentionally advancing clock.
Independent source/test review approved the correction. Repeated conflict attempts
retain the existing event-per-attempt behavior; this does not claim automatic truth
checking or new decision authority.

The final combined local Python 3.13 suite collected **356 tests: 336 passed and
20 Windows-only cases skipped**, in 82.641 seconds. Exact final package and
changed-source cross-OS results are recorded separately when complete.
Real provider, independent-person and operational
deployment gates remain open. The prior 8b33a8e checkpoint passed all twelve
[CI jobs](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34248482601) and all
four [HTTPS jobs](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34248511266),
with 351 tests per product job and 425 packaged HTTPS calls/four expected refusals.
Those results remain historical evidence and do not negate these newly found gaps.

## Requirement audit: alias resolution and reassignment inbox, 2026-09-08

The post-3121f47 audit found two gaps in the accepted GRAPH-01 and COORD-07 gates.
A unique frontmatter alias returned a candidate without a target, anchor validation
or backlink. Expired-lease acquisition by a different actor fenced the old worker
correctly but omitted that worker from the targeted ownership-change notice.
Both gaps were reproduced before correction; green historical checks did not
establish these missing cases.

Product graph lookup now resolves unique exact aliases after canonical paths and
basenames, retains ambiguity and case/Unicode diagnostics, and validates anchors
and backlinks. A portability notice requires canonical destinations for native
Obsidian links. Scoped rename canonicalizes affected alias references while
preserving explicit display labels, metadata, embeds, anchors and recovery originals.
Independent probes verified that a new filename cannot silently redirect an
unrelated alias link. This does not claim native bare-alias compatibility.

Lease reassignment captures the prior worker before replacing the owner and sends
one transactional notice to each distinct old/new/integration actor. Controlled
tests reproduce a stopped prior worker resuming its persisted cursor, exactly one
relevant notice, unrelated-actor isolation, rollback if notification fails,
idempotent retry and unchanged stale-proposal fencing. All 68 focused coordination,
CLI and migration tests passed on each local Python 3.13 and 3.12 run.

The extended packaged rename rehearsal passed 20 calls/two expected refusals on
both local runtimes using a labeled development package. Its bare alias resolves
the expected note/heading/backlink before rename and becomes a canonical link with
the original alias label afterwards; all private sentinel bytes and backups remain
intact. Independent source/test review approved both corrections. The final combined local
Python 3.13 run collected **351 tests: 331 passed and 20 Windows-only cases skipped**,
in 82.127 seconds, including the additional alias-collision refusal regression.
Exact committed package and cross-OS checks are recorded separately when complete; provider,
independent-person and operational deployment acceptance remain open.

## Repository separation

At the repository-separation checkpoint, Shared Memory had an independent private
development repository and publication was deferred. That visibility policy is
superseded by the experimental release scope above. The source was transferred
from commit `c4aaedbbeb959bce8b624efe2c83c91f96c8ee0d` with its history preserved.
The separation changes repository navigation and documentation, not runtime behavior.
Historical links below identify runs in the legacy repository and may require access
after it becomes private. They are not new-repository CI results. The new repository
checkpoint below records its own completed validation separately.

## Graph error-contract compatibility, 2026-09-08

The core path correction at `9a150a3` passed ten [matrix jobs](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34245369088).
Both Windows product jobs passed the new junction and rename regressions but failed
four subcases of one existing graph CLI test: the earlier shared root guard emitted
`project_path_unsafe` instead of the graph command's established `knowledge_root`.
The unsafe path was rejected before reads; this was an error-contract regression.
Each Windows job collected 345 tests, with four skips and one failing test method
containing four failed subcases. The candidate remains withheld.

The graph entrypoint now translates only that specific shared path error into its
existing graph code, while retaining all guards and other errors. The packaged
regression uses actual POSIX symlinks or Windows junctions for roots, ancestors and
`alias/..`, in both local and accepted modes, before private-state access. All nine
graph CLI tests passed on local Python 3.13 and 3.12. Independent review approved
the bounded correction. Exact corrected Windows execution is still required.

The same `9a150a3` [HTTPS trial](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34245368476)
passed all four jobs and 406 calls/four expected refusals. All three OS clients
matched accepted revision 5 and content hash, preserved private bytes and stopped
temporary processes. The subsequent correction changes only graph error reporting
and its regression, not the transport/client/authority code exercised by that trial.
Real storage-provider delivery, independent people and operational deployment remain
separate open gates.

## Selected-root and core path-boundary correction, 2026-09-08

The `24f1ff3` candidate is withheld. Its [matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34243071900)
passed ten jobs, but both Windows product jobs rejected valid rename plans with
`project_mismatch`: setup saved a canonical root while rename compared a lexical
path. The correction checks the original path for links/reparse points before
canonicalizing, then validates the canonical path and saved binding. Dedicated
Windows regressions cover case/short-name aliases and junction-root refusal.

An adjacent source review found that ordinary client scanning/materialization and
setup/private database paths still needed equivalent junction guards. Directory
junctions cannot be treated as harmless merely because `is_symlink()` is false.
The correction now shares original-path checks across client scanning/materialization,
setup, private files/tokens, database sidecars, delivery staging and local backend
traversal, migration previews, runtime install/rollback and retained backup hashing.
Raw `alias/../` components are checked before normalization. Protected directories
are pruned before enumeration. Canonical destination containment, backup checksums,
checkpoint verification and durability checks remain in place. This does not provide
an OS lock against hostile concurrent filesystem replacement.

Independent source/test review approved the combined changes. On each local Python
3.13 and 3.12 run, the core group collected 182 tests: 169 passed and 13 actual
Windows junction cases skipped; the adjacent group collected 62: 59 passed and
three Windows-only cases skipped. The final graph group on 3.13 collected 21:
18 passed and three Windows-only cases skipped. These groups overlap existing
regressions and must not be added together as distinct coverage. The final combined
Python 3.13 suite collected **345 tests: 324 passed and 21 Windows-only cases
skipped**, in 73.892 seconds. Actual Windows/macOS/Linux matrix and exact-source
HTTPS execution remain separate acceptance evidence.

The same candidate's [schema-2 HTTPS trial](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34243094389)
passed all four jobs and 423 packaged calls/four expected refusals. All three OS
clients reached revision 5 with matching content, preserved private bytes and
stopped temporary processes. This separate protocol result does not override the
failed Windows rename matrix or pass provider/independent-person acceptance.

## Scoped product rename and context validation, 2026-09-08

The new graph rename plan/draft/apply workflow preserves selected-folder boundaries
and uses ordinary authenticated proposals plus the existing client journal/backups.
The independent review reproduced a supplied JSON-null coordination file being
silently treated as omitted; rename, ordinary draft and preserved-draft promotion
now validate supplied objects before mutation. Packaged regressions cover malformed
shapes, valid context and actual omission. Independent probes confirm that a new
local edit after acceptance remains preserved and yields a correctly partial receipt.

The final local Python 3.13 suite collected **299 tests: 296 passed and three
Windows-only junction tests skipped**, in 76.122 seconds. The focused rename/client/
graph suite passed 87 of 90 with three platform skips on both 3.13 and 3.12;
following generic context fixes, all ten team CLI cases passed on both, with the
two new malformed-context cases independently rerun. Actual Windows execution and
the new 20-command packaged rename fixture were included in the matrix above; Windows failed before that fixture could run, while macOS/Linux completed it.

A separate fixture ran the actual packaged schema-2 rename inside an existing
registered Obsidian test vault, with private runtime state outside it. All 20 calls
passed, including two expected refusals, at revision 1/hash
`840c483d4f03c3bef38bc1450ce2789a33b7759d01b8ba1bd0bcf33afd3f98af`.
Obsidian **1.13.7 (installer 1.12.7)** resolved all six selected links; clicking the
rendered wikilink opened the renamed note and the native backlink pane showed the
three incoming Home references. Existing notes, known outer backlinks and app
configuration were preserved; only workspace layout changed. This proof used an
explicitly labeled development package; clean committed package identity/readback
is a separate checkpoint. It does not establish provider or independent-user readiness.

## Windows portability correction, 2026-09-08

The extension at `3c8e9e90e78e4b12890e13c1dd42a03a863ecab5` passed ten
[CI jobs](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34238239825) but
failed both Windows product jobs. The graph used directory-entry metadata whose
Windows file identity did not agree with an opened descriptor, matching the
[Python directory-entry contract](https://docs.python.org/3.13/library/os.html#os.DirEntry.stat). Backup and schema
upgrade attempted to flush read-only file descriptors, which Windows rejected.
That artifact is retained as a withheld development checkpoint.

The correction obtains uncached no-follow path identity before opening graph notes
and keeps descriptor identity/change checks. Graph traversal also rejects linked
roots/ancestors and excludes Windows junction/reparse entries, including validation
of the original CLI path before resolution can hide a junction. Backup flushes use writable,
nontruncating handles; flushing is still required, and failures still propagate.
Both local Python 3.13 and 3.12 runs collected **280 tests: 278 passed and
two real Windows-only junction fixtures were explicitly skipped**. The native-renamed
synthetic graph still resolves five notes/twelve edges without diagnostics.
Independent review approved the flush, replacement/mutation and junction boundaries.
The corrected e1d023c [matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34239839865)
passed all twelve jobs, including both actual Windows junction fixtures. Product
jobs each collected 280 tests: macOS/Windows passed 278 with two platform skips;
Ubuntu passed 277 with three. Every product job also passed the 57-call packaged
coordination rehearsal with four expected refusals.

The preceding 3c8e9e9 [HTTPS regression](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34238278569)
passed all four jobs and **123 packaged CLI calls**. All three OS clients reached
revision 3 with identical content and preserved private parent/settings/attachment
bytes. Task-owned processes stopped. The package SHA-256 was
`0ca9413784f0f77a87c757d4730be629ce90eb6c279015f145553823b3d832de`, identical to
the independently built/read-back local package. This tests schema-1 compatibility,
not the new distributed session workflow, provider receipt or independent people.

## Distributed schema-2 rehearsal and inbox resume, 2026-09-08

The distributed script now offers explicit `--coordination-schema 2`, retaining
schema 1 by default. The workflow dispatch input selects one schema for every
participant; signed rendezvous metadata binds that selection before downloaded
package execution. Each actor creates its own authenticated session. Same-base
proposals integrate at revisions 1–3; actual Windows-role and Linux-role handoff
continuations produce revisions 4–5. An origin's preserved draft is refused after
transfer while its base is still current, before the recipient acquires. The
recipient also proves stale-receipt refusal, targeted inbox acknowledgement and
fresh fenced acquisition. Exact private parent/settings/attachment bytes survive.

One-machine loopback selfchecks against the exact reviewed e1d023c executable
passed: schema 1 made 96 packaged calls/two expected refusals at revision 3;
schema 2 made 309 calls/four refusals at revision 5 with content hash
`34bbe57a2286cd4d98343d8fadf73cc74ac7e783f1ef3ece48535722cd0da764`.
Call counts include polling, not distinct coverage. All four processes stopped.
Independent review inspected the frozen script and both complete reports. The actual
[three-OS HTTPS run](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34241487058)
at private checkpoint `912ae9f94a050e382fa80fbffa76ae2049242331` then passed all
four jobs, with 396 packaged calls/four expected refusals, the same revision-5 hash
and preserved private fixture bytes. Each actual OS client used its own session;
temporary coordinator/tunnel processes stopped. Its package SHA-256
`5c2946d3513e6c1b07774d327830e5b1cc27557b582d6084407171051e2d1fab` matches
the independently built/read-back clean source package. Neither local role names
nor automated runners constitute independent people/provider TEAM-11.

The new inbox-resume acceptance test starts separate consumer processes against
the actual SQLite authority, persists a two-message-page cursor, resumes after new
addressed events arrive and checks all expected message IDs without omission or
duplicate processing. Acknowledgements survive reopening and are idempotent; another
actor cannot see or acknowledge those IDs. The focused coordination suite passed
44/44 on Python 3.13 and 3.12. This demonstrates the durable API, not an installed
always-on consumer or notification service.

## Coordination, graph and upgrade extension, 2026-09-08

The opt-in schema-2 extension passed **273/273 product tests**, with no skips, on
macOS/Python 3.13.15 and 3.12.13. Schema 1 remains the default. The extension adds
separate session identities, same-actor narrowed delegation, renewable fenced
leases, reserved outcome keys, versioned output/interface dependencies, targeted
policy/inbox updates, defect invalidation and explicit responsibility transfers.

Independent review reproduced an impersonation bug in development delegation before
this checkpoint. The corrected engine rejects both new cross-actor delegation and
retained cross-actor child/grandchild credentials without rewriting history. All
nine distinct-actor role combinations and the original integration bypass were
independently refused without database-byte changes. Same-actor narrowing and
ancestor revocation remain enforced. Actual packaged regressions also reject empty
or whitespace session credentials, empty delegation arguments and empty explicit
coordination configuration without database, private-session or project writes;
these inputs can never silently select owner credentials or schema 1. The independent 74-case coordination,
migration and maintenance suite passed on both runtimes. Policy revision history
prevents restrict-then-restore from resurrecting stale authority; unaffected roles
can retain valid context. Exact outcome keys remain reserved after completion.

The actual packaged CLI rehearsal passed **57 commands and four expected refusals**
on each runtime: separate owner/recipient credentials, duplicate outcomes, overlapping
leases, stale drafts and stale receipts, two accepted revisions, handoff/completion,
exact materialization and read-only graph. Private parent notes, home/instructions,
binary attachments and the immutable old draft remain unchanged. Reusing its output
directory rejects without changing the fixture. Run it with:

```sh
python scripts/rehearse_coordination.py --package /reviewed/shared-memory.pyz --output /private/fresh-rehearsal
```

The output contains synthetic credentials and private state. Only its sanitized
`report.json` is intended for inspection/sharing. The CI product matrix now runs
this rehearsal against its exact built package on each OS/runtime; remote results
must be checked separately before claiming this changed source passed there.

Upgrade tests cover seven actual process-kill boundaries, checkpoint drift, owner
authentication, exact retry and preserved legacy history. Backup verifies complete
history and rejects coordinator sidecars/shared-project destinations before writing.
Two independently inspected 73,400,320-byte immutable outputs remain retrievable;
paginated summaries measured 1,395 bytes instead of embedding the content.

The graph has 23 analyzer and eight packaged CLI tests. In a separate synthetic
existing vault, native Obsidian 1.12.7 displayed five selected notes with twelve
resolved links; graph/backlink navigation and native rename were exercised. Renamed
note bytes and original app configuration were preserved. Native rename also updated
one known outer-fixture backlink: it does not enforce the selected-folder write
boundary. The analyzer reads only its selected root and cannot certify parent links.
No live Vault migration or new vault registration occurred.

These are synthetic/local engineering results, not real provider delivery,
independent-recipient onboarding, hosted operations or completed TEAM-11. No public
release is authorized before finished V1.

## Private product repository checkpoint, 2026-09-08

At `3b648d08be8f47c698c47375e42c2ee9dc3a45c4`, the new repository's
[CI matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34181376740)
passed all twelve jobs and its
[concurrent HTTPS rehearsal](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34181380260)
passed all four jobs with **111 packaged CLI calls**. All three OS clients used the
same downloaded package, reached revision 3 and agreed on accepted content hash
`8d721b8696ffdabe16a392582867e2dc1080131db29acfab8e166d839fd31ff7`.
Private parent notes/settings/artifacts and original mixed-newline Unicode files
remained byte-identical. Premature handoff writes were refused; server/tunnel stopped.

The exact downloaded executable SHA-256 is
`9b9068f635a5f55410b64c680fcb5039aad8872a2752939f6541b5be2f7451b7`;
the committed source ZIP SHA-256 is
`a823065728e6285b7f49b46487324976a2380b1c6c4be03c683a2925a465842f`.
All 33 package entries and all 61 source files passed independent readback.
These synthetic OS actors do not establish independent human setup, provider
delivery, complete TEAM-11 or a production service. The private internal artifacts
are preserved; no release/tag was created. Subsequent provider implementation is
not included in this checkpoint.

## Immutable revision delivery implementation, 2026-09-08

The first explicit rclone adapter adds manifest-last immutable publication, bounded
verified fetch, private reviewed Drive configuration, duplicate/unsafe/native-document
refusal, and separate deletion-base receipts. The client checks current authenticated
metadata before any recovery or project write, then uses its existing journal and
draft protections. The CLI fetch path never substitutes coordinator snapshot bytes.
Initial attachment remains through the coordinator.

**174/174 product tests passed on macOS/Python 3.13.15 and 3.12.13, no skips.** This
includes 20 delivery tests, 17 downloaded-client tests and five binding/packaged CLI
tests beyond the previous 132. Independent review reran all 42 focused tests with no
skips or blocking findings. Actual installed rclone 1.75.0 local-backend transfer,
idempotent retry, accepted deletion and refusal of missing/corrupt remote fixture
bytes passed. These are local fixtures, not Google Drive requests.

CI now stages official rclone 1.75.0 using platform-specific reviewed SHA-256 hashes
in a disposable runner directory, so its Windows/macOS/Linux product jobs exercise
the actual local driver instead of skipping for missing rclone. The staging script
was executed on macOS arm64 and verified the downloaded archive hash before extracting
only its executable. Subsequent exact source `5a6fd30` passed the
[twelve-job matrix](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34232620856),
including real local rclone on every product OS. Its runtime-equivalent `7d88ce3`
passed the [four-job HTTPS rehearsal](https://github.com/Kian-hdr/isolinear-memory/actions/runs/34232511551)
with 98 packaged calls; `5a6fd30` changed only readiness documentation.
No Google Drive account authentication, publication, sharing or provider request has
been performed; actual account/recipient/mixed-device gates remain open.

## Completed c4aaedb cross-platform checkpoint, 2026-09-08

The [twelve-job matrix](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34180872359)
and its duplicate PR run both passed at
`c4aaedbbeb959bce8b624efe2c83c91f96c8ee0d`. The product suite collects 132 cases:
macOS executes all 132; Windows passes 130 with two explicit skips (POSIX hook
fixture and unavailable unsupported-Python interpreter); Ubuntu passes 131 with
one skip (unavailable unsupported-Python interpreter). Both Python 3.11 and 3.13
jobs passed on each OS; all six legacy toolkit/demo jobs also passed.

The [same-source HTTPS run](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34180872287)
passed all four concurrent jobs and 103 packaged CLI calls. All OS actors used
package SHA-256 `2c7cd1e5b3c11ddd586e24514f9b0f9f6bbfa9ab6657d90e56933e2fa89b33df`,
reached revision 3 and file hash
`8d721b8696ffdabe16a392582867e2dc1080131db29acfab8e166d839fd31ff7`,
and preserved private parent notes, settings and local attachments, including exact
mixed line endings and non-ASCII accepted text. Handoffs and premature-write
rejection passed; all task-owned processes stopped. These were synthetic automated
actors, not independent humans or real storage-provider delivery.

Terminal run metadata, all six product job logs, all four HTTPS reports, the exact
package and a verified 61-file source snapshot were captured privately before the
legacy repository became private. Both repositories were private at that checkpoint. No GitHub
release or public prerelease was created. The new repository retains source history;
its own validation remains distinct from these historical runs.

## Windows output correction, 2026-09-08

The corrected recovery source at `8c5c26ef6167dc3efb256ef798fb3744777af044`
passed the [four-job HTTPS run](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34180503539)
with 104 packaged calls, including exact existing mixed-line-ending and non-ASCII
content on all three OS clients. Its [full CI matrix](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34180503531)
passed ten jobs; both Windows product jobs exposed a real CLI output encoding bug
and a token-terminator assertion mistake. The downloadable candidate remained withheld.

Valid Unicode content could fail JSON output under a legacy Windows CP1252 pipe and
be mislabeled malformed project data. The CLI now emits ASCII-safe JSON escapes;
decoded Unicode values and UTF8 project bytes are unchanged. A real packaged-process
regression forces `PYTHONIOENCODING=cp1252` and `PYTHONUTF8=0`, and passed after failing
before the fix. Credential tests now deliberately use CRLF input, compare the parsed
credential value, and still require private credential bytes to remain unchanged
through interrupted and completed retries.

**132/132 product tests passed on macOS/Python 3.13.15 and 3.12.13, no skips.**
The completed remote result for the output fix is recorded above. New-repository
validation remains a separate check after the documentation/navigation transfer.

## Recovery hardening checkpoint, 2026-09-08

A subsequent bounded audit reproduced interrupted first-time setup, a skipped-revision
directory-to-file recovery failure, and first-import newline normalization. The
prepared b58ea16 downloadable prerelease was withheld; its successful earlier CI
and HTTPS run remain historical evidence for that exact source.

The corrected source adds immutable private setup intent and credential preservation,
atomic authority/manifest publication, bounded setup locking and exact retry binding.
Invalid owner inputs are rejected before creating private state, and different setup
identities reserve the selected root before materialization. Initial UTF8 import
preserves CRLF, LF, lone CR and missing final newline bytes. New setup records are
excluded from accepted content and migration output.

Directory conversion now processes eligible tracked deletions before writes, including
when a recipient skips intermediate revisions. Only empty obsolete ancestors required
for the conversion are removed; modified tracked files and private/untracked descendants
remain preserved and may block replacement. The stored journal format is unchanged.

**131/131 product tests passed with no skips on macOS/Python 3.13.15 and 3.12.13.**
New coverage comprises ten setup tests (including fifteen real subprocess hard-exit
boundaries and deterministic concurrency regressions), fourteen directory-transition
tests (including injected I/O failure/reopen), and one private-setup exclusion test.
Existing engine/client/maintenance/CLI tests also passed. Independent focused review
reproduced the original failures and verified the corrections. These boundaries do
not certify physical power loss or every filesystem. Setup, installation and directory
conversion require supported same-filesystem hard links.

The subsequent remote result and Windows output correction are recorded above.
This section preserves the earlier local 131-case checkpoint; it is not the final
release result.

## Published development branch and cross-platform CI, 2026-09-08

The reviewed source is published on
[the preserved source revision](https://github.com/Kian-hdr/isolinear-memory/tree/c4aaedbbeb959bce8b624efe2c83c91f96c8ee0d).
This is a development branch, not a stable V1 release or a repository rename.

The [first run](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34178714443)
passed ten of twelve jobs. Both Windows product jobs exposed a fixture newline
mismatch: Windows text-mode writes produced CRLF while the test expected LF.
The runtime correctly preserved the actual bytes. Commit
[`9214375`](https://github.com/Kian-hdr/isolinear-memory/commit/9214375ea778c4c650def5ecb5f253756d218f49)
uses explicit UTF8 fixture bytes and adds a mixed-line-ending roundtrip, bringing
the product suite to 106 tests. The
[corrected run](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34178908410)
passed **all 12 jobs** on that exact commit. The six product jobs use Python
3.11/3.13 across Windows, macOS and Ubuntu. macOS executes all 106 tests; Windows
skips the POSIX-only injected-hook fixture and unavailable unsupported-Python
fixture; Ubuntu skips only the unavailable unsupported-Python fixture. Skips are
not counted as passed cases. All six legacy toolkit/demo jobs also passed.

Actual provider transport, independent recipient operators and same-project
mixed-OS TEAM-11 remain distinct requirements. Automated hosted OS actors are
labeled explicitly and do not count as independent human onboarding.

## Concurrent same-project HTTPS evidence, 2026-09-08

[Run 34179509646](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34179509646)
passed all four jobs at exact source commit
`b58ea168f4c18ef16db87dc69b64a454d48673c3`: one Linux coordinator and concurrent
macOS, Windows and Linux clients. These are automated hosted OS actors with
synthetic identities, not independent humans or live storage-provider clients.

All four reports agree on project identity, revision **3**, file hash
`91ebe9250283e0a8834d1e4551264b5742842c5840483af09650b79fc51c7461`,
and exact package SHA-256
`993434e0cf3305b717c719e123502cf19fa453f211c88fcdd94285e5d1fffaf2`.
The package was built once from the clean reviewed source and distributed with a
signed run/attempt/source rendezvous; clients verified identity and bytes before
execution. This does not claim byte-identical independent builds across OSes.

The run executed **99 packaged CLI calls**. Three proposals used revision zero;
the integration owner reviewed exact content, accepted all three and verified
compatible stale rebases. All clients verified exact materialized UTF8 bytes and
accepted receipts. The macOS to Windows to Linux handoff completed, and both
premature writes were rejected. Existing instructions, parent-vault notes, Obsidian
settings and local binary attachments remained byte-identical. Every report
records its task-owned processes stopped; the temporary testing tunnel ended.

The [same-commit twelve-job CI](https://github.com/Kian-hdr/shared-obsidian-workspace/actions/runs/34179509594)
also passed, retaining the 106-case suite and documented platform skips above.
The HTTPS run uses a temporary testing tunnel, not a persistent production service.
Provider delivery, independent operator onboarding, provider offline/recovery and
the rest of TEAM-11 remain open. The fixture is in
[`scripts/rehearse_distributed.py`](scripts/rehearse_distributed.py), with the
[bounded workflow](.github/workflows/team-integration.yml).

## Local pre-upload checkpoint 0.2.0, 2026-09-08

**105/105 product tests passed on macOS/Python 3.13.15 and 3.12.13**, no skips:
29 engine, 7 assignment-limit, 7 acceptance-boundary, 14 client, 3 offline-reconciliation,
14 maintenance, 23 legacy CLI compatibility and 8 packaged team CLI/loopback tests. These exercise real modules/processes and archived CLI
bytes. Independent review found and verified fixes for interrupted installation,
private migration exclusions, cross-project binding, malformed HTTP envelopes,
Git checkout hooks, cross-owner authority transfer and database hot-journal recovery.

- Concurrent processes contend for claims and revision acceptance. Conflicts preserve
  both proposals; responsible owners authenticate semantic decisions separately.
- Seven added actual acceptance subprocess-kill boundaries cover snapshot/state/
  proposal/conflict/event writes and before/after commit. Recovery preserves the
  prior state before commit; lost post-commit responses retry without a second
  accepted revision. This is selected application-boundary coverage, not filesystem
  internals or physical power-loss certification.
- Seven dependency/budget tests verify completion gating, exact proposal/file/UTF8
  byte limits and unchanged durable state on rejection. Three offline tests advance
  accepted context while a client is disconnected, then exercise compatible rebase,
  preserved conflict and deduplication using the original saved proposal base.
- Eight materialization interruption points preserve post-crash edits. A real killed
  SQLite writer left a hot DELETE journal; recovery restored exact accepted snapshot
  and event history. This goes beyond a caught-exception rollback test.
- The actual packaged Uvicorn 0.52.4 server passed **16 CLI commands** with a fixture
  TLS certificate/verified CA, authenticated recipient, exact revision receipt,
  handoff, completion and consistent backup. The fixture server was stopped.
- Ten added pagination/detail regressions verify bounded status and chronological
  event pages, authenticated exact detail retrieval, and integrity checks outside
  the requested page. Full chain verification still scales with history length.
- An independent agent followed the owner setup in a fresh nested-vault fixture:
  nine commands passed and all eight original files remained byte-identical.
- An earlier 0.2.0 source-versioned 1,000-note/10-member/50-revision synthetic local benchmark measured ~34 ms p95
  acceptance, ~175 ms receipt, ~1.14 s unchanged refresh and ~0.98 s first materialization.
  No production workload capacity or network latency guarantee is established.

Core/client are stdlib; optional server dependency pins are recorded separately.
TLS used two synthetic clients on the same Mac, not independent users/cloud storage.
Provider adapters verify local bytes in already-authorized folders; automatic access,
vendor API adapters, real upload/receipt, Windows/Linux execution and mixed-OS TEAM-11
remain unverified. Local facts/reviewer evidence do not prove arbitrary prose correct.
A separate attempt used the unsupported system Python 3.9 by mistake; packaged
commands correctly refused it. Its failed/skipped test log is preserved separately
and is not counted as supported-runtime evidence.
The old 0.1.0 and toolkit archives remain preserved; no live Vault migration, installed
skill upgrade, public source upload or repository rename was performed.

## Product CLI preview 0.1.0, 2026-09-08

The local executable preview bundles toolkit 1.3.0. It is not a stable Product V1
release and has not been published. All checks below ran on macOS.

- **23 packaged acceptance tests passed** on Python 3.13.15 and Python 3.12.13,
  with no skips. Tests build and execute the actual `.pyz`, including the installed
  unsupported Python 3.9 rejection, JSON envelopes, identity/hash checks, relocated
  joins and the real claim/change/handoff/accept/complete flow.
- Rejection cases preserve project bytes: invalid identity, changed package or
  tracker, unsafe archive paths, generated-path symlinks/type collisions, external
  home pointers, invalid actors and attempted project-root overrides.
- Six additional commands ran against the delivered package in a saved synthetic
  existing-vault fixture and relocated recipient copy. Three private parent/settings
  files stayed byte-identical. Shared mode correctly reported partial readiness.
- Every executable archive member was hash-checked against BUILD.json. Source and
  package identities are recorded with delivery evidence. Hashes detect mismatched
  bytes, not an independently authenticated publisher or actor.

The runtime still uses advisory coordination. No coordinator service, authenticated
membership, atomic proposal acceptance, provider adapter, live receipt or background
watcher is implemented. Windows/Linux execution, a clean recipient installation,
provider delivery and mixed-OS TEAM-11 remain unverified. Configured CI jobs have
not run for this candidate. See [the product guide](docs/PRODUCT-V1.md) and
[the acceptance roadmap](docs/READINESS.md).

## Local 1.3.0 candidate, 2026-09-08

This candidate is prepared locally from public revision
`3a48bf4c52af837d8c0a98c9adaefe3816ee8ca8`. It has not been published and its updated
CI workflow has not run on GitHub. Existing installations remain unchanged.

### Passed locally

- **56 workspace regressions** on macOS/Python 3.9.6 with PyYAML 6.0.3.
- **7 diagnostic regressions**, including no-write behavior, missing tracker in an
  existing workspace, missing canonical home, explicit local-only mode, no false
  remote receipt, and never executing target-supplied tracker code.
- Full demo using actual CLI commands, two fictional sequential actors, expected
  ownership/handoff rejection and exact-content checks. See the saved run report
  for individual outcomes. Plain-folder and nested existing-vault modes use the
  same core; neither launches Obsidian or an AI agent.
- Different vault-relative layouts accept byte-identical shared project files;
  parent private notes and configuration are preserved. The portable Base filter
  scopes to its own sibling Items folder in documented direct-open semantics.
- Recursive directory changes, files over 20 MiB, undeclared target drift and
  completion drift are detected. Rejected operations under regression leave
  records unchanged. Legacy hash-baseline review preserves immutable history.
- Skill validation and Git whitespace checks passed.

The demo's acceptance checks prove only its tiny synthetic outputs. Shared-folder
claims remain advisory. Directory hashing excludes Coordination/Items and rejects
symbolic links. Exact file hashes stream bytes; hashes do not authenticate actors
or prove semantic correctness. See [the schema](skills/setup-shared-project-workspace/references/record-schema.md).

### Remaining gates

No fresh-recipient installation, live independent-agent collaboration, provider
upload/receipt, two-device conflict handling, crash-recovery campaign, scale test,
or production certification is established. The 1.3.0 relative dashboard has
structural tests and official syntax support, but native populated rendering and
embedded/sidebar behavior were not verified. Open it directly in main content;
embedded/sidebar use is unsupported. Folder-only setup requires no GUI check.

The new GitHub workflow includes diagnostics and a demo in its OS/Python matrix,
but it is only configuration until the candidate is published and those jobs pass.
For adoption criteria see [the readiness roadmap](docs/READINESS.md).

### Upgrading

Review generated-file diffs and back up existing installations. Do not automatically
upgrade a teammate's live project while onboarding. Old active `directory` or
`too-large` baselines report drift until the owner reviews the actual contents and
records the new baseline with evidence. Legacy fixed-path dashboards need a reviewed
upgrade for different vault layouts. No historical records are silently migrated.


## Portability refactor 1.2.0, 2026-09-05

All **45 regression tests** passed locally on macOS with Python 3.9.6 and
PyYAML 6.0.3. The additional cases cover:

- Copying a workspace to a different local root and checking the recipient's files.
- Normalizing absolute in-project targets to relative paths and detecting overlapping
  absolute/relative claims, including a claim on the whole project.
- Rejecting external, home-relative, and parent-traversal targets without writes.
- Diagnosing legacy machine-specific work, event hashes, and project-home pointers
  without silently rewriting records.
- Reusing `Home.md`, requiring an in-project home, and using portable separators.
- Detecting an enclosing Git repository for nested projects.
- Detecting a changed vault layout and validating a reviewed dashboard update.
- Safely serializing dashboard folders containing Unicode, apostrophes, colons, and
  quotation marks. Characters invalid in Windows filenames use serialization tests.

The source and all four pre-refactor commits were inspected for personal account
addresses, private sharing links, and author-machine paths. None were found. The
actual portability defects were Drive-specific onboarding defaults and runtime
acceptance of machine-specific paths. The GitHub source URL and MIT copyright
attribution remain public project identifiers, not account or vault configuration.

The setup and teammate prompts now distinguish local-only, Git, shared-folder, and
hybrid access. Independent review checked that local-only needs no remote/account,
recipients use their own paths and identities, dependencies follow the selected
workflow, and authorized local installation still includes missing Obsidian and
Homebrew when chosen. Skill validation and documentation link, format, YAML, and
targeted private-reference checks passed.

Consult the [workflow runs](https://github.com/Kian-hdr/isolinear-memory/actions/workflows/test.yml)
for Linux, macOS, and Windows results on Python 3.9 and 3.13. A workflow definition
alone does not establish a passing run.

These tests do not prove fresh-machine installation, protected authentication,
Obsidian UI rendering, another person's access, or actual multi-device synchronization.
Existing installed skills and project-local trackers need a reviewed upgrade.
Legacy absolute-path records require explicit mapping and migration; the toolkit
does not automatically migrate them or clear their diagnostics by superseding them.

## Historical initial publication, 2026-09-04

### Passed locally

- All 31 bundled regression tests on macOS with Python 3.9.6 and PyYAML 6.0.3.
- Documentation smoke test in a disposable Obsidian-shaped project: unconfigured
  audit, no-write preview, retrofit, workspace validation, and repeat-run idempotence.
- Preservation of the copyable `AGENTS.md`, existing home note, and research note
  during that retrofit.
- Relative Markdown link checks and YAML syntax checks across the distribution.
- Byte-for-byte comparison of runtime scripts and dashboard assets with the installed skill.
- Targeted distribution scan for private local paths, project identifiers, and common
  credential patterns. This is a publication check, not a comprehensive security audit.

### Scope at initial publication

The packaged runtime scripts and dashboard are copied from the existing
`setup-shared-project-workspace` skill. Personal names in test fixtures and the record
schema example were replaced with generic identities. The installed source skill
was not modified. The repository adds general vault instructions, distribution
documentation, an MIT license, development requirements, and CI configuration.

### Limits at initial publication

Local tests do not establish cross-device locking, provider upload, another person's
access, or real-time synchronization. Obsidian dashboard rendering and Windows
PowerShell instructions were not manually exercised during this publication pass.

The GitHub Actions workflow runs the bundled Python tests on Linux, macOS, and Windows
with Python 3.9 and 3.13. Consult the actual workflow run for its current result;
the existence of the workflow file is not evidence that those jobs passed.

## Historical local setup instruction update, 2026-09-04

The setup prompt, teammate prompt, skill entrypoint, and supporting documentation
now authorize required local dependencies and configuration, including missing
Homebrew when chosen, Obsidian installation/launch, and opening the correct vault.
An independent scenario review covered a fresh machine, installation preferences,
missing PATH entries, Markdown-only use, unsupported platforms, and enforced
approval/authentication gates. The skill validator and documentation link/format
checks passed. Runtime scripts and dashboard assets were unchanged.

The revised skill guidance was also synchronized to the maintainer's installed
skill after preserving its previous instruction files. No fresh-machine installer,
administrator/authentication flow, or recipient app launch was executed for this update.

## Vault profiles development acceptance, 2026-10-10

New folder setup supports team, personal and project profiles with safe custom
project directories. Optional format-3 profile metadata preserves joining and
crash recovery; populated folders are not reorganized. Personal instruction
seeds omit manual contributor logs and mandatory verification templates while
retaining useful sources, accuracy and recovery. Profile-aware exact/hybrid recall
and source-hash-checked show search personal Notes (Resources opt-in) or declared
project directories, preserving private/nested project/path boundaries.

Python 3.13 acceptance: 11 profile setup tests, 11 existing folder CLI tests,
17 setup recovery tests and 41 retrieval tests passed. A legacy timeout-coverage
regression identified during the first retrieval run was corrected and all
41 retrieval tests then passed. Packaged synthetic acceptance passed setup, sync,
resume, exact recall, hybrid recall and hash-checked show across all three profiles.
Ten generated Mermaid blocks and diff whitespace checked successfully. These
results establish local behavior, not provider receipt, disclosure permission,
measured token savings or a published release. Full integrated regression and
local installation status are recorded in the private task receipt.

Integrated regression ran 592 tests with 21 skips. Two failures were identified:
a deadline-coverage assertion used pre-fix code loaded at suite start, and the
synthetic release checkout omitted the newly required runtime modules. The latter
fixture now explicitly includes those modules and the profile guide without
relaxing assertions. All 46 retrieval/release tests then passed on final source.
The full suite was not repeated after those narrow corrections. The checksum-bound
development runtime and both local command aliases were updated, retaining prior
versions and existing capture-job bindings. This is a local development update.

## 0.6.0 release acceptance, 2026-10-10

The local Python 3.13 full product suite passed 593 tests with 21 platform/tool
skips. The maintained development environment passed 58 workspace tests and
7 diagnostic tests. The clean 0.6.0 package passed three-profile setup, capture,
resume, exact/hybrid retrieval and hash-checked expansion; release checksums,
source-commit metadata, skills and setup prompt were inspected. A two-contributor
project test preserved both person/agent labels in recoverable history.

Initial Windows CI identified test-side universal-newline normalization in five
hybrid source-hash assertions. The runtime's original-byte hash contract was
retained; the helper now reads bytes and decodes UTF-8 without newline conversion.
An explicit CRLF fixture and all 20 hybrid tests passed locally. No hash/span
assertion was relaxed. The refreshed CI matrix supplies the final cross-platform
release evidence; see the repository pull-request checks and release notes.
