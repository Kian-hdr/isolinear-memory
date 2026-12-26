<p align="center"><strong>Isolinear Memory</strong></p>

<p align="center">Persistent, source-linked Markdown memory for people and AI agents.</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/isolinear-memory-dark.png">
  <img src="assets/isolinear-memory.png" width="96" height="96" alt="Isolinear Memory: connected memory lattice">
</picture>
</p>

<p align="center">
<a href="SETUP-PROMPT.md#copy-the-install-prompt"><img src="docs/assets/downloads/Install_Prompt.svg" width="240" height="48" alt="Install Prompt — open and copy the complete agent setup prompt"></a>
</p>

<p align="center">
<a href="https://github.com/Kian-hdr/isolinear-memory/releases/download/v1.0.0/isolinear-memory-1.0.0.zip"><img src="docs/assets/downloads/download_1.svg" width="240" height="48" alt="Download Isolinear Memory ZIP"></a>
</p>

<p align="center"><a href="https://github.com/Kian-hdr/isolinear-memory/releases/tag/v1.0.0">Version 1.0.0</a> · Python 3.11+ · macOS, Linux and Windows</p>

<p align="center"><a href="SETUP-PROMPT.md">Set up with an agent</a> · <a href="docs/INSTALL.md">Manual installation</a> · <a href="docs/MCP.md">MCP integration</a></p>

Isolinear Memory gives your agents durable access to the knowledge you keep in ordinary Markdown files. A new chat can retrieve relevant decisions, sources and current work without replaying its full conversation history. Notes stay in their original folders, and the runtime captures supported changes in recoverable history.

## Global and project memory

| Memory folder | Purpose |
| --- | --- |
| **Global memory folder** | Store general knowledge and retrieve from explicitly connected, authorized project folders. |
| **Project memory folder** | Maintain an independent project's notes, instructions, identity and history. Searches and capture stay within that folder. |

Connect up to 32 authorized project folders. A global search identifies each result's source and can expand exact current lines by hash. Disconnecting a project removes it from future global search without deleting its notes or history. Each connection uses its existing private device binding.

- **Local and offline:** work in your normal editor, with or without Obsidian. No hosted service is required for local use.
- **Source-linked retrieval:** exact and optional hybrid search return bounded evidence with source path, line range, hash and coverage diagnostics.
- **Recoverable change history:** capture supported Markdown edits, reconcile compatible offline changes and retain conflicting versions.
- **Agent integration:** native file access, a CLI and an optional read-only local MCP adapter provide the same selected-folder boundary.

## Get started

### Set up with an agent

1. Select the folder that should hold your memory. Keep personal, company and unrelated project scopes separate.
2. Open the [Install Prompt](SETUP-PROMPT.md#copy-the-install-prompt), use the code block’s Copy button, and paste it into your agent with authorized file access. It detects your OS, offers standalone or full-experience setup, verifies releases, and follows the [installation guide](docs/INSTALL.md).
3. For a new empty folder, choose its layout. Existing folders retain their layout, identity and history.
4. Verify the installed version and an isolated local capture or existing authorized captured change.

### Manual installation

Download the matching [runtime package](https://github.com/Kian-hdr/isolinear-memory/releases/download/v1.0.0/isolinear-memory-1.0.0.pyz), [source kit](https://github.com/Kian-hdr/isolinear-memory/releases/download/v1.0.0/isolinear-memory-1.0.0.zip) and [SHA256SUMS](https://github.com/Kian-hdr/isolinear-memory/releases/download/v1.0.0/SHA256SUMS). Follow the [checksum-verified installation steps](docs/INSTALL.md). macOS and Linux support the command launcher; Windows can invoke the verified `.pyz` through Python.

After installation, choose existing, explicitly authorized physical folders and substitute their paths in these commands. Create empty directories first for new folders.

```bash
isolinear-memory setup "/path/to/global-memory" --memory-scope global --folder-profile personal
isolinear-memory setup "/path/to/project-memory" --memory-scope project
isolinear-memory connect-memory "/path/to/global-memory" --folder "/path/to/project-memory"
isolinear-memory recall "/path/to/global-memory" "specific search terms" --max-bytes 8192
```

Use `connected-memory` to list connections and `disconnect-memory GLOBAL --project-id PROJECT_ID` to remove one. Where a binding uses explicit private state, supply its original `--state-dir` and `--folder-state`. A global hit includes `source_id`; pass `--source-id` when expanding an individual connected source with `show`.

| New folder profile | Starting layout |
| --- | --- |
| Team | `Raw/`, `Wiki/`, `Output/` |
| Personal | `Notes/`, `Resources/` |
| Project | Your chosen domain folders |

### Update an existing installation

1. Retain the original folder, private device state, recovery material and prior package.
2. Verify and install the versioned runtime and update any managed launcher or capture service according to the [upgrade guide](docs/INSTALL.md).
3. Coordinate older writers before migrating shared-provider metadata. Existing format-3 folders retain their identities and recoverable history; historical formats 1 and 2 use their separate explicit backed-up conversion.

## Optional companion tools

Use the same selected Markdown memory folder with the tools that suit your workflow. Choose the full experience in the [Install Prompt](SETUP-PROMPT.md#copy-the-install-prompt) to have your agent configure compatible companions.

| Tool | What it adds | Install |
| --- | --- | --- |
| **[Obsidian](https://obsidian.md/download)** | Browse and edit notes, follow backlinks and explore document connections in the existing memory folder. | [Download Obsidian](https://obsidian.md/download) and open your selected folder as a vault. |
| **[Star View](https://github.com/Kian-hdr/star-view)** | Explore your Obsidian notes and links as an interactive 3D galaxy. | In Obsidian 1.13.0+, search for **Star View** in Community plugins, or follow the [plugin's installation guide](https://github.com/Kian-hdr/star-view#install-and-open). Run **Star View: Open graph**. |
| **[Glancemark](https://github.com/Kian-hdr/glancemark)** | Render Markdown in Finder Quick Look with formatted headings, tables, code, images, diagrams and math. | [Download for Mac](https://github.com/Kian-hdr/glancemark/releases/latest), or use the [Homebrew cask](https://github.com/Kian-hdr/homebrew-glancemark). Open Glancemark once, then select any Markdown file in Finder and press **Space**. The current release requires macOS 14+ on Apple Silicon. |
| **[Visual Studio Code](https://code.visualstudio.com/docs/languages/markdown)** | Cross-platform Markdown editing and rich preview for users who prefer a code editor. | [Download VS Code](https://code.visualstudio.com/download). |
| **[Git](https://git-scm.com/downloads)** | Optional versioned review for code or documentation kept in a Git repository. | [Download Git](https://git-scm.com/downloads). |

All companions are optional. Preserve the original notes, links, layout and private Isolinear binding. Star View requires Obsidian; Glancemark supplies Finder preview on supported Macs, without changing the user's preferred editor. Isolinear Memory’s native Markdown workflow works independently.

## Release qualification

1.0.0 establishes the supported direct-folder core contract. The current public runtime supports local Markdown editing, history recovery, global and project scope, bounded evidence retrieval, optional local MCP, and checksum-verified installation on macOS, Linux and Windows. The macOS capture installer manages an optional local writer. Other systems can run manual capture or their existing scheduler.

The separate historical coordinator, hosted service, and real provider-delivery and independent-recipient workflows retain their own [readiness criteria](docs/READINESS.md). See [feature status](docs/FEATURE_STATUS.md) and the [validation record](VALIDATION.md) for the exact supported scope and evidence.

Measured improvements originated in 0.8.0 and are retained in 1.0.0. Nine alternating trials on identical 100-note fictional folders recorded these median local latencies against 0.7.2:

| Operation | 0.7.2 | 0.8.0 candidate | Reduction |
| --- | ---: | ---: | ---: |
| Cold setup | 331.79 ms | 270.40 ms | 18.5% |
| Full sync | 256.35 ms | 226.95 ms | 11.5% |
| Incremental capture | 224.10 ms | 209.34 ms | 6.6% |

See the [reproducible paired measurements](benchmarks/memory_folder_pair_results_0.8.0.json) for the source revisions, p50/p95, resource counters and scope limits. These are local synthetic measurements, with no claim about hosted services or physical-device/provider latency.

## How it works

There are four places to distinguish:

| Place | What belongs there |
| --- | --- |
| Selected project folder | Authored Markdown, routing files, project identity and portable history |
| Private storage on each device | Rebuildable search index, causal baseline and recovery state |
| Folder provider, if configured | Transport of the chosen project files to authorized copies |
| Agent context | The current task, relevant instructions and selected source evidence |

<!-- BEGIN GENERATED MERMAID: 01-shared-folder.mmd -->
```mermaid
flowchart TB
  accTitle: One source of knowledge, local and remote access paths
  accDescr: Desktop agents use native files, CLI or optional local stdio MCP over one selected Markdown project. Private indexes are rebuildable. A phone without a mirror needs a separately deployed authenticated remote service or an existing provider connector. Remote access and client acceptance are separate from the local release.
  subgraph A["DESKTOP WITH A LOCAL MIRROR"]
    AE["Person or agent"] --> AM["Native files or Isolinear CLI<br/>optional local stdio MCP"]
    AM <-->|"scoped reads"| AF["Selected Markdown project<br/>instructions + canonical notes<br/>portable causal history"]
    AM <-->|"derived state"| AS["Private device storage<br/>rebuildable index<br/>baseline + recovery"]
    AE -->|"native edits"| AF
  end
  AF <-->|"background file transport<br/>if configured"| P["One chosen folder provider"]
  subgraph B["REMOTE ACCESS: SEPARATE DEPLOYMENT"]
    BE["Phone, tablet or remote agent<br/>without a local mirror"] -->|"authenticated access"| BM["Remote MCP service<br/>authorized provider-backed projection<br/>or existing provider connector"]
    BM --> O["Bounded source evidence<br/>revision or hash + coverage<br/>verify each intended client"]
  end
  BM <-->|"authorized source reads"| P
  AF --> V["Routine local save<br/>verify local readback<br/>leave upload queues alone"]
```
<!-- END GENERATED MERMAID: 01-shared-folder.mmd -->

The selected folder is the authority for its authored knowledge. A private search
index helps find passages; it can be rebuilt. The provider transports files, while
the agent receives bounded evidence. Each authorized desktop copy needs its own
private device state. Local-only use needs no folder provider.

### A typical work session

1. Read `AGENTS.md`, `INDEX.md` and the relevant current handoff.
2. Use a native read for a known note, or search when its location is unknown.
3. Expand evidence when the returned excerpt leaves a fact or qualification missing.
4. Complete the work and update the existing canonical note with durable results,
   sources, open work and next steps. Read the saved file back.
5. Let configured local capture run in the background, or run one bounded manual
   `sync` when automatic capture is not available.

A fresh chat can resume from that authored handoff. Shared files do not transfer
an agent's live conversation context by themselves.

## Retrieve evidence without loading the whole memory folder

`recall` returns small source-linked hits. Its default limit is five hits and a
2 KiB response budget. Each hit identifies the source path, heading, exact lines,
excerpt and SHA-256 hash. Coverage fields report unavailable, truncated or
unsearched material. A no-hit or partial result is not proof that a fact is absent.

```bash
isolinear-memory recall . "project owner" --max-hits 2 --text
isolinear-memory recall . "delivery constraints" --strategy hybrid --max-hits 2 --text
```

Use `.` only from inside the intended project. Read a known file directly.
Start with two hits in text form for agent use; ask for more only when needed.
Keep JSON for scripts. Exact recall is the default.
Optional hybrid recall combines lexical matches, titles and a bounded subset of
explicit note links. It requires no embedding model. The configured profile
controls retrieval folders: team defaults to `Wiki/`, personal to `Notes/`, and
projects to their declared domain folders, alongside the root routing files.
See [retrieval scope](docs/PRODUCT-V1.md#optional-hybrid-retrieval) for opt-in sources
and coverage limits.

<!-- BEGIN GENERATED MERMAID: 05-recall-and-index.mmd -->
```mermaid
flowchart TB
  accTitle: Retrieve small evidence, expand only when needed
  accDescr: Known notes can be read directly. Discovery uses exact recall or optional hybrid lexical and explicit-link ranking within the selected profile. Current Markdown is checked before small cited hits are returned. Coverage limits remain visible. Expand only missing detail, with stale source hashes refused.
  Q["Agent needs evidence"] -->|"known source"| N["Read targeted note or section"]
  Q -->|"discovery"| S["Selected project + profile scope<br/>root AGENTS and INDEX<br/>no parent or sibling discovery"]
  S -->|"default"| P["Exact recall<br/>path / title + FTS5<br/>bounded scan fallback"]
  S -->|"optional"| I["Hybrid recall<br/>lexical ranking + one-hop wikilinks<br/>no embedding model"]
  P --> V["Verify current source + excerpt"]
  I --> V
  V --> O["Bounded cited packet: at most 5 hits<br/>path + heading + lines + SHA<br/>partial coverage remains explicit"]
  N --> D{"Enough evidence?"}
  O --> D
  D -->|"yes"| A["Use evidence for the task"]
  D -->|"missing detail"| H["show / MCP fetch<br/>path + SHA + 1-80 lines<br/>check current hash"]
  H -->|"matches + fits budget"| E["Return exact bounded lines"]
  H -->|"changed"| X["Refuse stale evidence<br/>recall again"]
```
<!-- END GENERATED MERMAID: 05-recall-and-index.mmd -->

Candidates are checked against current local source bytes before evidence is
returned. Warm indexed search can still leave new or changed paths unsearched.
Use a targeted native read or deliberate `--refresh` when current coverage is
needed; refresh may encounter a slow or unavailable cloud-backed file.

When an excerpt is insufficient, use `show` with the returned path and hash:

```bash
isolinear-memory show . --path "Wiki/Project Brief.md" \
  --sha256 HASH_FROM_RECALL --start 1 --end 20 --text
```

Substitute the actual source path, hash and needed line bounds. `show` returns up
to 80 exact lines per request and refuses a changed source. A search excerpt that
already contains all required facts and qualifiers can be sufficient; a heading-only
hit still needs expansion. Fetching the same evidence twice adds context cost.

### Bootstrap packets and retained evidence

`context-packet` reads complete `AGENTS.md`, complete `INDEX.md` and one explicitly
selected canonical note or unique Markdown heading, including its subsections:

```bash
isolinear-memory context-packet . --path "Wiki/Project Brief.md" \
  --heading "Current handoff" --max-bytes 8192
```

All required sources must fit. Missing, unsafe, ambiguous or over-budget input
returns no partial packet. The tool does not decide which handoff is important,
summarize its contents or silently trim a stop condition.

Optional evidence receipts let a caller omit an exact passage it still retains,
after source revalidation. They are local-context identifiers, not a replacement
for the text. Discard them after reset, compaction or uncertain retention and
request the evidence again. Short or one-off passages can cost more with receipts.
See [context packets](docs/PROGRESSIVE-CONTEXT.md) and
[evidence receipts](docs/EVIDENCE-RECEIPTS.md).

An MCP server cannot remove old messages from a host's context. Smaller future
responses and an external index help control what gets loaded next; the host still
owns conversation compaction and context-window behavior.

## The knowledge graph

A knowledge graph maps **explicit references between documents**. For example, a
project brief can link a decision to its supporting evidence and implementation
work. Isolinear reports the links, backlinks and unresolved targets so an agent can
follow the right sources or inspect reference health.

<!-- BEGIN GENERATED MERMAID: 06-knowledge-graph.mmd -->
```mermaid
flowchart TB
  accTitle: Illustrative document graph from explicit note links
  accDescr: Inside one selected root, a project brief explicitly links to a storage policy with a decision relationship. The policy explicitly links to a storage check as evidence and an implementation work note as work. An unresolved depends_on reference produces a link_missing diagnostic, not a missing-note node. These are authored references, not inferred relationships or proof of factual correctness; inspection is read-only.
  subgraph S["SELECTED PROJECT: READABLE NOTES"]
    P["Project brief"] -->|"decision"| D["Storage policy"]
    D -->|"evidence"| E["Storage check"]
    D -->|"work"| W["Implementation<br/>work"]
  end
  D -.->|"unresolved depends_on"| M["Diagnostic: link_missing<br/>no target note"]
  E ~~~ M
  W ~~~ M
```
<!-- END GENERATED MERMAID: 06-knowledge-graph.mmd -->

```bash
isolinear-memory graph .
```

The command returns JSON with nodes, edges, backlinks, source locations and
diagnostics. It reads a bounded selected folder tree and does not change notes,
rewrite links, infer semantic relationships or decide whether a statement is true.
Its graph-inspection scope is documented separately from `recall`'s profile scope.
Keep reports private when their note names or links are private; inspect the needed
summary or edges instead of loading a whole graph into model context.

For a project with `Decisions/` and `Evidence/` folders, two supported
ways to write an explicit relationship are:

```markdown
[Supporting evidence](../Evidence/Storage%20Check.md)
[[Decisions/Storage Policy]]
```

Link-bearing frontmatter such as `evidence: "[[Storage Check]]"` can also name a
relationship. Ambiguous, missing or unsafe targets are reported rather than
silently guessed. Supported syntax and limits are in the
[knowledge graph guide](docs/KNOWLEDGE-GRAPH.md).

There are **two different graphs** in the system. The knowledge graph connects
notes through their references. The history graph connects captured versions
through their parent events, helping reconcile offline changes. A link between
notes does not grant access, authenticate an author or prove factual agreement.

## Save history and handle offline edits

A normal save writes the Markdown file locally. `sync` compares observed files
with the private causal baseline, captures supported changes, and reconciles
complete history that is already visible in the selected project:

```bash
isolinear-memory sync . --brief
```

Configured macOS capture can do this outside the agent. A partial capture leaves
the saved Markdown in place and reports the gap. Capture is not a complete backup
of every attachment or a guarantee that a provider cannot overwrite uncaptured work.
Retain appropriate backups and provider history.

<!-- BEGIN GENERATED MERMAID: 02-edit-and-deliver.mmd -->
```mermaid
flowchart TB
  accTitle: Local save, history capture, provider delivery and recipient receipt
  accDescr: A Markdown save is local. Manual sync or an optional macOS capture job records history and private baseline state. A separately configured provider may deliver project files. A recipient must observe and sync them; missing sources or parents remain partial.
  E["Person or agent edits Markdown"] -->|"1. save local bytes"| S["Selected project file"]
  S --> T{"Capture trigger"}
  T -->|"manual on any supported OS"| M["Run Isolinear sync"]
  T -->|"optional macOS job"| A["Scheduled local capture"]
  A --> X["Compare with private baseline<br/>capture edits + reconcile visible arrivals"]
  M --> X
  X -->|"2. local history"| H["Portable immutable events<br/>in selected project folder"]
  X --> B["Private baseline + recovery<br/>outside synced folder"]
  X -->|"unavailable or incomplete"| Q["Partial result<br/>saved Markdown remains"]
  H -->|"3. configured transport"| P["Chosen provider<br/>delivery checked separately"]
  P --> R["Authorized other copy<br/>observe arriving files"]
  R --> Y["Recipient runs sync<br/>check event parents"]
  Y -->|"4. independent readback"| V["Recipient receipt verified"]
  Y -->|"parents missing"| D["Defer reconciliation<br/>keep received history"]
```
<!-- END GENERATED MERMAID: 02-edit-and-deliver.mmd -->

| Observation | What it establishes |
| --- | --- |
| Local readback | The intended file bytes are present on this device |
| Local capture | Isolinear recorded the observed supported version and history |
| Provider delivery | An explicitly checked transport delivered files |
| Recipient readback | The other device read the intended content and history |

Routine note work verifies local readback; local capture has its own status.
An explicit delivery test can check the latter two observations; ordinary note work does not inspect Drive/OneDrive apps,
upload queues or background syncing.

<details>
<summary>How offline versions and conflicts are preserved</summary>

<!-- BEGIN GENERATED MERMAID: 03-offline-and-conflicts.mmd -->
```mermaid
flowchart TB
  accTitle: Offline edits keep ancestry and visible conflicts
  accDescr: Two offline copies can edit from the same base. Complete parent events permit compatible text to merge. Missing parents defer reconciliation, while overlapping edits keep both versions for evidence-backed resolution. No timestamp selects a winner.
  B["Known common version"] --> A["Copy A edits offline<br/>capture event with parent"]
  B --> C["Copy B edits offline<br/>capture event with parent"]
  A --> P["Provider exchanges project files<br/>when connected"]
  C --> P
  P --> H{"Are required parent<br/>events available?"}
  H -->|"no"| D["Defer affected event<br/>preserve incoming history"]
  H -->|"yes"| T{"Are text changes<br/>compatible?"}
  T -->|"yes"| M["Merge text + record ancestry<br/>review factual meaning"]
  T -->|"no"| K["Keep both versions<br/>write readable conflict report"]
  K --> R["Authorized editor resolves<br/>with chosen text + evidence"]
```
<!-- END GENERATED MERMAID: 03-offline-and-conflicts.mmd -->

Each captured event names its known parents. Once complete parent history arrives,
compatible text changes can merge. Missing parents defer reconciliation.
Overlapping edits preserve both versions and a readable conflict report for
resolution. Timestamps do not select the factual winner. Explicit `delete` and
`rename` operations record intent; a missing provider file is not a deletion.
Folder rename does not automatically rewrite backlinks.

</details>

## Devices and access

| Environment | Practical route |
| --- | --- |
| Desktop with a local mirror | Native files or CLI; optional fixed-project stdio MCP |
| Authorized remote computer with a mounted mirror | The same selected-folder workflow on that computer |
| Phone or tablet without a mirror | A separately deployed authenticated remote MCP service, or an authorized provider connector |

The released local MCP adapter exposes three read-only tools: search, exact fetch
and authored context. It is optional and uses a separately pinned SDK. It does not
create a public HTTP endpoint or stay reachable while its computer is asleep.
See [MCP setup](docs/MCP.md).

The separate private hosted pilot also supports a compact provider directory and
fallback to an agent's authorized Drive/OneDrive connector. This avoids requiring
a full hosted mirror for provider-backed source access. It is a separate component;
installing the public runtime does not install that service or add a directory tool
to the local adapter. See [feature status and component boundaries](docs/FEATURE_STATUS.md).

A remote service needs its own hosting, authentication, source permissions,
freshness checks and client acceptance. This public release does not provision
those accounts or include private deployment bindings. Test the actual client and
allowed corpus; a synthetic endpoint test does not establish real-note access.

For shared folder use, choose one provider per physical project. Authorized people
receive access through that provider and set up their own private device state.
Folder selection does not grant access. Google Drive, OneDrive, iCloud Drive and
operator-managed Nextcloud are alternative transports, not automatic bridges.

<details>
<summary>Local-only use and folder-provider choices</summary>

<!-- BEGIN GENERATED MERMAID: 04-provider-options.mmd -->
```mermaid
flowchart TB
  accTitle: Local-only use or one provider per physical project
  accDescr: Isolinear Memory works in a local Markdown folder. To share a project, choose one configured provider for that physical folder. Google Drive, iCloud Drive, OneDrive and operator-managed Nextcloud are alternatives, not bridges. Verify files and history on each recipient device.
  P["Selected physical project"] --> C{"Share this project?"}
  C -->|"yes"| S["Choose one folder provider<br/>Google Drive / iCloud Drive<br/>OneDrive / operator-managed Nextcloud"]
  C -->|"no"| L["Local only<br/>no provider required"]
  S --> D["Authorized other copy<br/>if files arrive"]
  D --> V["Recipient reads content<br/>and runs sync"]
```
<!-- END GENERATED MERMAID: 04-provider-options.mmd -->

See [provider guidance](docs/PROVIDERS.md) for platform and delivery details.

</details>

## Privacy, compatibility and limits

- Private indexes contain derived passage text. Keep them, credentials and recovery
  material outside shared storage. Source filters are not a secret classifier.
- Portable history may retain text removed from current notes. Choose the correct
  sharing boundary and use backups appropriate to the records.
- Person/agent labels are asserted attribution, not authenticated identity.
- Original Markdown remains readable in other editors. Obsidian is optional; Git
  can continue to manage code and reviews independently.
- Format-3 folders use `.isolinear-memory.json` and `.isolinear-memory/`. Upgrades
  preserve identities and history. Coordinate existing writers and older devices
  before upgrading shared provider metadata. Existing legacy entry points remain
  available for compatible managed upgrades. Formats 1/2 require their explicit
  backed-up workflow conversion.
- Token savings depend on the task. JSON, hashes, receipts and discovery have
  overhead. [Measured fixtures](docs/CROSS-DEVICE-OPTIMIZATION.md) and
  [validation evidence](VALIDATION.md) distinguish reference tokens from total
  model usage, billing, answer quality and physical-device acceptance.

## Portable Agent Bundles

Build from this checkout with Python 3.11 or later. The published 1.0.0
download predates Agent Bundles. Use fictional project folders for this example.

```sh
python3 scripts/build_product.py --output local.pyz
python3 local.pyz agent-bundle create Atlas Kite Marsh
```

Review the summary, files, size and exclusions before approving export. Recipients
can open the ZIP offline and search the selected projects without inheriting the
sender's accounts. See the [format and transfer example](docs/AGENT_BUNDLE.md)
and [agent operating guide](skills/setup-isolinear-memory/Agent_Bundle.md).

## Documentation

| Need | Guide |
| --- | --- |
| Give an agent a complete setup request | [Setup prompt](SETUP-PROMPT.md) |
| Install, update or roll back | [Installation](docs/INSTALL.md) |
| Use the commands and understand profiles | [Operating guide](docs/PRODUCT-V1.md) |
| Set up background local capture | [Automatic capture](docs/AUTOMATIC-CAPTURE.md) |
| Inspect links, backlinks and graph diagnostics | [Knowledge graph](docs/KNOWLEDGE-GRAPH.md) |
| View diagram sources and SVG fallbacks | [System diagrams](docs/DIAGRAMS.md) |
| Connect a local agent through MCP | [MCP guide](docs/MCP.md) |
| Understand context cost and selective adaptations | [Cross-device design](docs/CROSS-DEVICE-OPTIMIZATION.md), [research](docs/RESEARCH-CROSS-DEVICE.md) |
| Review what was tested | [Validation](VALIDATION.md), [benchmarks](benchmarks/README.md), [agent compatibility](docs/AGENT-COMPATIBILITY.md) |
| Work with retained coordinator projects | [Historical coordinator guide](docs/COORDINATOR-WORKFLOW.md) |

## Development and license

Build with `scripts/build_product.py`. Release assets come from an exact clean
committed revision through `scripts/build_release.py`; each release includes a
source manifest and external checksums. The [CI workflow](.github/workflows/test.yml)
covers macOS, Linux and Windows.

[MIT licensed](LICENSE). Created by Kian Konrad. The name is inspired by
[Star Trek's isolinear chips](https://www.startrek.com/en-un/news/below-deck-with-lower-decks-403-move-along).
[Icon source and exports](assets/README.md).
