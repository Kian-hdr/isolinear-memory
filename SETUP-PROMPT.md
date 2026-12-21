# Isolinear Memory Install Prompt

Use the **Copy** button at the top right of the single prompt block, then paste it
into an agent with authorized local file access. Select your memory folder or
provide its location. The prompt supports standalone setup or the complete
experience with compatible optional tools, including Obsidian, Star View and
Glancemark. It also works for updates and repair.

A phone without a local mirror needs an existing authorized remote connection.
This local setup request does not provision a hosted memory service. See the
[client and MCP guide](docs/MCP.md).

## Copy the Install Prompt

```text
Set up or update Isolinear Memory in my selected folder and offer the complete
experience with compatible companion tools.

1. Establish the boundary. Use the exact folder I supplied or deliberately
   selected. If it is unclear, ask for the folder before changing anything.
   Read its existing AGENTS.md and INDEX.md when present. Discover the existing
   project identity, profile, provider, private binding and capture configuration.
   Preserve populated layouts, source files, attachments, instructions, history,
   conflicts, credentials and read-only restrictions. Do not include a parent
   memory folder or initialize another identity for an existing project.

2. Detect my operating system, OS version and hardware architecture, and check
   which compatible tools are already installed. Offer two choices: standalone
   Isolinear Memory, or the full experience with optional visual editing and
   exploration tools. Recommend only compatible companions, and once I choose
   the full experience, install or update them without asking again for routine
   steps. If I choose standalone, skip companion installation. Always preserve
   existing application settings and unrelated projects.

3. Install a verified release. Follow the published Isolinear Memory installation
   guide, using the same release tag as the downloaded assets:
   https://github.com/Kian-hdr/isolinear-memory/blob/v1.0.0/docs/INSTALL.md
   Verify the runtime against its external SHA256SUMS before execution. Verify
   any source-kit or skill ZIP against that same external checksum file too.
   Run helper installers only from the matching verified extracted source kit,
   never from a same-named script in my selected project. If the
   asset is unavailable or mismatched, report that exact gap; do not substitute
   an unreviewed build. Keep the runtime, private index, baseline, recovery and
   credentials outside shared storage, and retain the prior package for rollback.
   On macOS/Linux, install the checksum-bound isolinear-memory command and update
   any existing managed compatible launcher. On Windows, use compatible Python with the verified package.

4. Configure the selected project. For a new empty folder, infer team, personal
   or project scope from my purpose. Team knowledge starts with Raw/Wiki/Output.
   Personal memory uses concise topic notes without manual team contribution
   registers or mandatory verification templates. Project memory uses folders
   designed for its domain, lifecycle, assets and deliverables. Use the supported
   --folder-profile and repeatable --project-folder options. Create meaningful
   AGENTS.md, INDEX.md and a brief/current handoff for a new project. Preserve an
   existing folder's layout and profile. Choose --memory-scope global for general
   memory with explicit project connections, otherwise project. Formats 1/2 require their documented
   backed-up migration path, never a reset or replacement identity.

5. Configure the optional companions when I selected the full experience.
   On macOS, Glancemark provides a formatted Markdown preview in Finder Quick
   Look and a native editor. The current release requires Apple Silicon and
   macOS 14 Sonoma or newer. Check actual hardware and release requirements
   rather than assuming all Macs are supported. Reuse compatible installed
   Glancemark or install from its official release:
   https://github.com/Kian-hdr/glancemark/releases/latest
   Use the matching signed/notarized DMG and published checksum, or the official
   Homebrew cask if Homebrew is available:
   https://github.com/Kian-hdr/homebrew-glancemark
   Open Glancemark once to register its Quick Look extension. Verify a supported
   Markdown file displays formatted headings and content in Finder using Space.
   Preserve my default editor and other extensions; if selecting a Quick Look
   provider requires my choice or OS action, explain the supported step. On
   unsupported Macs and non-macOS systems, skip Glancemark.

   If Obsidian is installed, reuse it. In a full setup, offer to install Obsidian
   from its official download if it is absent and I want a graphical editor:
   https://obsidian.md/download
   Open only the explicitly selected memory folder as an Obsidian vault, reuse
   its configuration if present, and preserve other plugins, settings and notes.
   If the full experience includes Obsidian, install Star View for that vault.
   Check Obsidian 1.13.0 or later and the plugin's supported platform requirements.
   Prefer the verified Star View listing in Obsidian Community plugins, or use
   the matching official release and verified SHA256SUMS for manual installation:
   https://github.com/Kian-hdr/star-view/releases/latest
   Preserve any existing plugin data and settings. Enable only the selected
   plugin through Obsidian's supported controls, run Star View: Open graph, and
   verify the graph opens in the selected vault. Report platform-specific checks
   and any OS or application consent that requires my action. Never activate
   Star View in unrelated vaults. If Obsidian or the plugin cannot be installed
   on this platform, continue Isolinear setup and report the specific limitation.

   For other operating systems, optionally suggest VS Code's Markdown preview
   (https://code.visualstudio.com/docs/languages/markdown) if useful. Git is
   optional for existing source-controlled projects; do not initialize a
   repository or change my other editor/default settings without a request.

6. Keep everyday use simple. Instructions should route agents through AGENTS.md,
   INDEX.md and the relevant canonical note. Use native reads for known paths,
   bounded recall for discovery, and hash-checked show when an excerpt lacks
   needed facts or qualifiers. Use the graph for explicit-link inspection, not
   as routine context to load in full. After substantive work, update the existing
   canonical note with durable results, sources, uncertainty, artifact links and
   next steps, then read the file back. Avoid transcripts and temporary chatter.

7. Verify local capture. Reuse a valid existing capture job. Configure automatic
   capture only where supported; this release supplies a macOS installer. On
   other hosts, use the existing scheduler or one bounded manual sync. Verify a
   small authorized note change, or a suitable existing captured change on an
   update, against its local history. Do not invent project facts for the test.
   If capture fails, preserve saved Markdown, report the error once and continue
   feasible note work. Use the supported verified metadata upgrade; preserve all existing project IDs,
   note bytes and history. Coordinate compatible writers before shared-provider
   upgrades. Retain conflicts and pending recovery.

8. Respect access and delivery limits. Use one provider per physical project;
   local capture is not proof of remote receipt. Routine saves finish with local
   file readback. Do not open Drive/OneDrive apps, inspect upload queues, poll,
   force sync, restart clients or change sync settings to verify those saves.
   Remote source access without a mirror and an explicitly requested delivery
   investigation are separate tasks. Configure optional MCP only when needed:
   the released local adapter is read-only stdio, not a phone backend. Preserve
   provider grants and host authentication/OS protections.

Finish by reporting the actual installed version, selected folder and profile,
what was preserved or created, the local capture check, companion app/plugin
versions, which optional items were installed, reused or skipped and any
remaining limits. Separate completed checks from unsupported or untested device/provider behavior.
```
