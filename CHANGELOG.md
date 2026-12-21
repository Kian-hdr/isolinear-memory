# Changelog

## 1.0.0

- First 1.0 release of the direct Markdown memory folder core. Format-3 folder
  metadata, private bindings, and portable history remain compatible with 0.8.0.
- Refresh the README around global and project memory, installation and
  measurable local behavior. Document the supported core and separate historical
  coordinator, hosted-provider, and physical-device acceptance limits.
- Synchronize release, runtime and installation metadata with the 1.0.0 version.

## 0.8.0

- Add global memory folders and independently connected project memory folders, with
  source-attributed CLI and MCP retrieval and binding checks on subsequent reads.
- Use `.isolinear-memory.json` and `.isolinear-memory/` for new direct folders.
  Upgrade eligible legacy format-3 folders with a private recovery intent and preserve
  original memory, history and identity. Coordinated provider upgrades require other
  writers to be stopped and compatible. Historical coordinator conversion stays explicit.
- Use canonical branding for new private state, launchers and capture installations;
  upgrade existing managed integrations without creating duplicate writers.
- Reduce repeated macOS path traversal during capture and retrieval without removing
  ancestor or source validation.

## 0.7.2

- Use ordinary Markdown by default. Obsidian vaults remain compatible, and
  legacy tracker setup offers the Bases dashboard with `--obsidian-dashboard`.
- Reduce repeated work during warm recall and verify the package without
  extracting unused toolkit files. Returned passages still use live source checks.
- Document the two-hit text workflow for compact agent retrieval.

## 0.7.1

- Rewrite the README around setup, storage, retrieval, explicit knowledge links,
  context limits and device access, with shared editable diagrams and SVG fallbacks.
- Clarify the setup prompt and both setup skills, including platform-specific
  installation/capture, existing-project preservation and conditional evidence expansion.
- Package the updated guidance with the existing source-preserving runtime behavior.


## 0.7.0

- Add optional complete authored bootstrap packets and context-local evidence
  receipts. Preserve exact source hashes, scope, final stop conditions and full
  original notes/history; reset callers retrieve full evidence again.
- Add an optional official-SDK read-only stdio MCP adapter for the same selected
  local project, with three bounded tools and a single evidence representation.
- Make local readback the routine save boundary in generated instructions and
  skills. Explicitly prohibit routine cloud-app/upload-queue/status checks.
- Unify the approved graphite Icon Composer artwork, light/dark exports and local
  MCP discovery icons. Bind release artwork to its checked branding manifest.
- Document the existing remote-connector path, phone/iPad scope and acceptance
  limits, source-led Hindsight/Scion adaptations and measured optimization bounds.
- Preserve ordinary native/CLI/offline behavior and existing profiles. The pending
  optional Hindsight runtime adapter and private deployment bindings are not part
  of this release. No hosted real-data or universal client acceptance is claimed.


## 0.6.0

- Add team, personal and project vault profiles. Team vaults retain Raw/Wiki/Output;
  personal notes omit manual contributor audit and verification boilerplate; project
  vaults use domain-specific folders while retaining shared contributor history.
- Persist optional profile metadata through joining and interrupted initialization.
  Preserve existing manifests, populated layouts, identities and causal history.
- Make exact and optional hybrid recall plus hash-checked source expansion honor
  personal and declared project folders with existing private/nested-project boundaries.
- Add dependency-free lexical/title/explicit-link ranked hybrid retrieval with
  optional ISO-date excerpt filters, source checks and bounded partial coverage.
- Refresh the setup prompt, skills and installation guidance for profile-aware use.


## 0.5.2

- Replace the initial lattice artwork with a centered, four-node memory emblem.
  Equal spacing and opposing color pairs keep the native icon balanced in Apple
  system light and dark appearances, including small sizes.
- When a slow provider stalls broad file listing, continue bounded capture of
  previously known note paths. Mark the scan incomplete, defer materialization
  and full-audit claims, and discover new files after a later complete listing.

## 0.5.1

- Seed new projects and update agent guidance so durable task documentation can be
  the default: update a canonical Wiki note with sourced findings, decisions,
  artifact links and status, then read back the edit. Existing projects retain
  their instructions and can adopt this rule through a targeted edit. Keep
  transient chat and duplicate progress logs out of memory.
- Add a bounded local capture-health summary for agents. Routine capture and
  provider diagnostics stay in the background; material save or requested-delivery
  gaps remain explicit. The existing file and provider boundaries are unchanged.
- Replace the connected-pages artwork with a colored memory lattice. Icon Composer
  supplies Apple system light/dark backgrounds with separate foreground palettes;
  public PNG, SVG, ICNS and wordmark assets use the same motif.

## 0.5.0

- Adopt **Isolinear Memory** as the public source/release name. Preserve
  `shared-memory` as an optional launcher alias and
  `setup-shared-project-workspace` as a packaged legacy skill. Portable project
  metadata, history, IDs and the internal `shared_workspace` module do not change.
  Release assets and commands use the Isolinear name.
- Add bounded, source-linked `recall` and hash-checked `show` over existing Markdown.
  A private rebuildable SQLite FTS5 index accelerates search; direct bounded reads
  remain available when the index is absent or incomplete. No extraction LLM,
  hosted memory service or new canonical store is required.
- Add atomic `append-row` for large Markdown tables without returning the full note
  to model context. Keep normal canonical edits native and preserve folder format 3.
- Bound folder-lock waits and report safe capture phases/OS error labels. Normal
  sync reuses validated private canonical history for matching provider duplicates;
  full status continues auditing provider bytes. Local capture never proves delivery.

## 0.4.0

- Skip untracked symlink/reparse directories without weakening tracked-path boundaries.
- Seed only empty new workspaces with Raw/Wiki/Output and concise routing instructions.
- Add bounded `--brief` folder output and model-independent automatic capture setup.
- Shorten setup and skill context; preserve native note editing when capture is unavailable.


## 0.3.0, direct-folder workflow

- Ordinary note editing is the default. Local saves and captured change history no
  longer depend on a coordinator, proposal queue or designated integrator. Reviews
  are optional after edits, without hidden automatic approval.
- Add format-3 portable history, per-device baselines, compatible text reconciliation,
  preserved conflicts and explicit evidence-backed resolution/delete/rename commands.
  Rename does not rewrite backlinks; capture provenance is self-asserted.
- Add explicit backed-up conversion from the retained coordinator workflow, keeping
  old history and project identity. Provider ACLs and local read-only bindings remain.
- Synchronization uses one chosen provider. Google Drive, iCloud, OneDrive and
  Nextcloud guidance separates offline availability from actual remote receipt;
  no bridge, managed hosting or automatic provider provisioning is introduced.
- Update setup prompt, distributed skill and four diagrams for the direct workflow.
  Exact release checks are recorded in VALIDATION.md; historical counts below do
  not establish new folder/provider acceptance.

Older entries retain their dated workflow and publication statements.

## 0.2.1, local compatibility candidate, unreleased

- Add opt-in Markdown content mode for existing Vaults: preserve untracked attachments,
  non-Markdown artifacts and nested legacy coordination files without treating them
  as root knowledge edits. Already accepted files remain managed.
- Bind the choice to setup intent and versioned folder/client metadata; preserve
  default behavior and refuse implicit conversion. Existing format2 folders require
  a compatible client. This is not an authority-wide client-version handshake.
- Public distribution remains v0.2.0 until a separate reviewed release. Whole-Vault
  filesystem graph limits, real provider delivery and hosted operations remain separate.


## 0.2.0

Normal public release with a direct agent-guided entry point: paste the setup
prompt, select a folder, and complete setup. Obsidian remains optional.

- `setup` discovers saved project binding, supplies private local defaults for new
  owners, resumes interrupted setup and preserves edits as recoverable drafts.
  Existing team projects join their original authority using their own membership.
- Missing established authority fails safely instead of recreating revision zero.
- Default imports and untracked scans exclude credential/runtime paths while
  preserving their files. Existing accepted history is not silently reclassified.
- The prompt, skill and complete normal release package use the same workflow.
  Local use requires Python; cross-computer use requires an authorized reachable
  coordinator with verified TLS and separately issued member credentials.

- Migration dry runs use the bounded graph analyser for Markdown, wikilinks,
  aliases and anchors, preserving explicit ambiguity and parser-limit diagnostics.
- Plans refuse observed file/directory changes, and exclude credential/runtime
  subtrees before traversal. They remain read-only and do not authorize migration.
- Graph edges expose only validated local requested paths for actionable missing
  references; external, private and outside-scope destinations remain redacted.

## 0.2.0-alpha.1

First public experimental release of the independent Shared Memory product.
The package reports runtime version `0.2.0`; the release tag identifies its alpha
maturity. This is suitable for disposable trials and controlled pilots, with
reviewed backups and explicit integration ownership. Stable V1 acceptance remains
open in [READINESS.md](docs/READINESS.md).

- Ordinary project folders and readable Markdown, including selected folders
  inside existing Obsidian vaults. Obsidian is optional.
- Local SQLite authority and authenticated HTTPS team coordinator, atomic
  accepted revisions, preserved proposals and factual-conflict review.
- Opt-in session coordination with bounded ownership, handoffs, dependencies,
  interfaces, policy checks, defect records and durable targeted inboxes.
- Offline drafts, external-edit preservation, recoverable materialization,
  verified backups and explicit schema upgrades.
- Read-only graph inspection and reviewed selected-folder note renames.
- Explicit immutable-revision delivery adapter with local rclone fixtures.
  Actual Google Drive account delivery remains unverified.
- Exact-byte trusted tracker installation across line endings, including Windows,
  with explicit review required for existing drift.
- Verified package installation and rollback, owner/join guidance, copyable
  setup prompt, standalone SVG/PNG/macOS icon, and separate legacy skill bundle.

Windows, macOS and Linux automated coverage and bounded real Mac/Linux agent
trials are recorded in [VALIDATION.md](VALIDATION.md). Automated participants are
not independent human operators. Physical Windows onboarding, full mixed-device
provider acceptance, production capacity and long-running hosted operation remain
unverified. No automatic agent wakeup service or native app is included.

## Historical versions

The bundled `1.3.0` advisory tracker and `0.1.0` CLI milestone are compatibility
components, not earlier stable versions of the authoritative team product. Their
implementation history and dated checks remain in Git and the validation record.
