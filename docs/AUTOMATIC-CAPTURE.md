# Automatic local history capture on macOS

A selected existing format-3 folder workspace can capture edits every 60 seconds
without calling a model or asking an agent to construct a shell command. Editors
continue saving ordinary files. Capture records observed changes and reconciles
history; it does not extract knowledge from conversations, upload provider files,
prove remote receipt, or establish factual agreement.

The installer uses a per-user LaunchAgent with absolute Python and runtime paths,
a `ProgramArguments` array, `StartInterval`, and no shell or persistent AI process.
The script is copied into private Application Support so moving the checkout does
not break the service. The installed Python interpreter and `.pyz` must remain at
the configured paths. Install once per selected workspace on each editing Mac.

## Prepare and install

Use the actual physical paths of the installed compatible runtime, Python 3, the
selected workspace and its existing private state. No setup, migration or new
identity is performed. The state argument is the same one used successfully by
`sync`; a legacy connection wrapper's `folder/` binding is detected.

```sh
python3 scripts/install_capture.py '/absolute/selected workspace' \
  --state-dir '/absolute/private state' \
  --runtime '/absolute/installed/isolinear-memory.pyz' \
  --python '/absolute/python3' \
  --sha256 '<independently verified runtime digest>'
```

Without flags this prints a plan and makes no changes. Repeat with `--install` to
install and load it. `--interval 30` through `--interval 3600` changes the cadence;
60 seconds is the default. Installation requires macOS and a logged-in GUI session.
The expected digest must come from a verified build/release record; merely hashing
an untrusted download does not establish authenticity. Every run checks the
runtime SHA-256 and refuses unexpected replacement. Installation checks the saved
project binding and runtime integrity before changing configuration; it reports
`capture_verified: false` until a later full capture actually succeeds. Read-only bindings, wrong identities, symlink paths and
private state inside the selected workspace are refused. Private state must also
stay outside other cloud-provider roots; known CloudStorage, iCloud, OneDrive, Google Drive, Dropbox, Nextcloud
and Box path names are rejected, but arbitrary provider locations cannot be inferred automatically.

The LaunchAgent plist lives in `~/Library/LaunchAgents`. Its private configuration,
runner and latest result live under
`~/Library/Application Support/Isolinear Memory/Capture/<workspace-path-hash>/`.
On update, the installer verifies and stops the existing managed legacy service,
archives its original plist, relocates its private capture directory and rebinds
the standard private state before starting the canonical service. Recovery retains
prior configuration and results. An ambiguous dual installation is refused.
Configuration and results are owner-readable/writable; the capture directory is
owner-only. No credentials or file contents are included in the configuration.
Previous changed configuration/runner/plist versions are retained in that private
directory. Repeating installation uses the same label, rather than creating a
second job. History and the underlying private device state remain untouched.

## Avoid repeated idle work

Each scheduled check first verifies the runtime checksum and writable binding,
then scans file metadata under the selected workspace. The fingerprint includes
relative paths, inode/device, type, size, nanosecond modification/change times,
and all portable history entries. Directory descriptors are opened without
following symlinks; an incomplete scan disables this optimization.

If the fingerprint matches the **pre-sync** fingerprint of the latest successful,
ready capture, and its configuration/binding/runner are unchanged, the check skips
the full runtime. It refreshes `checked_at`, records `mode: unchanged`, and preserves
`synced_at` from the actual full capture. Storing only the pre-sync fingerprint
ensures an edit made during sync is checked again on the next pass. Sync's own
new history entries can cause one extra full pass before the workspace settles.

A partial result, failure, timeout, changed configuration or missing fingerprint
requires another full sync. Even an unchanged workspace gets a full sync after
ten minutes, measured against both wall and monotonic clocks. A backwards change in either
clock forces a fresh full capture. This bounds the cache's lifetime and
checks private baseline/event state that the workspace scan does not cover.

If broad provider metadata traversal times out, the runtime attempts bounded
capture of paths already known to the private baseline or scan index. The result
stays partial with `scan_coverage.enumeration_complete: false`; materialization
and full-audit promotion wait for a later complete traversal. New paths cannot
be discovered in this fallback, and an unseen file is never treated as a delete.

During normal sync, a provider history file whose content-addressed name and size
match an already validated private canonical event is not reread. The bounded
result reports `provider_duplicate_bytes_unverified`; this is a local convergence
optimization, not verification of the provider copy's bytes or another device's
receipt. `folder-status` remains the full provider-byte audit and can be slower on
large cloud-backed folders. New or size-mismatched provider events are read and
validated normally.

Metadata is an idle-work hint, not proof of unchanged content against deliberate
metadata manipulation or a broken filesystem. The periodic full runtime remains
the authority for history validation. Run the normal `sync` command for an immediate
full check. `duration_seconds` measures each capture invocation; `mode` distinguishes
full `sync` from `unchanged` checks so observed performance is not confused with
the scheduling interval. No model is involved in either mode.

On Windows, creation-time `st_ctime` cannot validate an in-place edit, so folder
sync disables metadata-only reuse. Each run attempts a bounded byte audit of at
most 500 eligible notes; a larger workspace may remain `partial` with
`scan_coverage.audit: metadata_unavailable` rather than claim ready. Its native
Markdown and preserved history remain intact. A full `folder-status` audit is
available but can take longer on cloud-backed storage.

## Inspect, repair and stop

Agents can check local capture health privately with `--status --brief`. It emits
only `local_capture` (`ready`, `partial`, `failed`, `stale`, `no_result`,
`configuration_changed`, `unloaded`, `unconfigured`, `configuration_invalid`,
or `unavailable`) and `attention_required`. Missing or malformed private
configuration also returns only these bounded fields, without a path. A ready result
requires no routine message to the person. If capture is incomplete, preserve
the saved Markdown and any existing history, then record the failure for private
recovery. Surface it to the person only when the current saved result is at risk,
requested cross-device delivery remains unresolved, or an action from them is
needed. Never describe provider delivery as verified from local capture alone.
Use full `--status` only when diagnosing a problem. The scheduled runner itself
prints nothing on a normal run, and its early configuration errors use a safe
code in launchd logs without private path or note text.

After a job is verified ready, a device-local agent instruction may identify
automatic capture as active for that selected project. Keep this device-specific
signal out of synchronized `AGENTS.md`, and refresh it when job health changes.
Without a current signal, one bounded agent-run sync is the safe fallback. In a
synthetic GLM 5.3 check, an active watch loop alone did not tell the agent to
skip a redundant manual sync; an explicit project instruction did.

Run `python3 scripts/install_capture.py '/absolute/selected workspace' --status` to inspect whether launchd has loaded the job
and read the latest result. A loaded job does not prove the last sync succeeded;
check `last_result.ok`, its timestamp, and readiness. Status exits zero only when
the job is loaded and the latest capture is successful, ready, and recent. It exits
2 when missing, stale, failed, unloaded, or requiring attention. A missing result means no
completed run has been recorded. Errors are stored in `last-result.json`, whose
error details are bounded and replaced on the next run, not appended indefinitely.
Missing interpreter/runner failures can prevent that result from updating; inspect
`launchctl print gui/$(id -u)/<label>` using the exact label returned by the plan.
The last result records a bounded phase and safe OS error label on failure, without
storing note content or raw subprocess stderr. Folder locks time out after ten
seconds rather than waiting indefinitely.

Use the same project-only command with `--uninstall` to unload the selected job and move its plist into private
recovery. This preserves shared history, private baselines, the runner and the last
result. Other jobs are not touched. Status and uninstall read the saved private configuration, so they remain available
even if the runtime, workspace or state files have disappeared. Keep the original
workspace path argument to identify its installation.

A run holds a nonblocking private lock in addition to launchd's per-job scheduling;
the runtime still applies its normal folder locks. Runs time out after five minutes
and report failure. A nonzero runtime exit, malformed JSON, or `ok: false` cannot
be reported as successful capture. A successful runtime response with partial
readiness retains `ok: true` (the command completed), sets `attention_required`,
and makes the runner exit 2. Installation success means the job was loaded; it does
not certify that a capture has finished. When the Mac sleeps or the user logs out,
capture is not continuous. After the next successful run, inspect readiness when
conflicts or provider arrivals need attention. On non-macOS systems this installer
only prepares a plan; use the ordinary compatible sync command or a separately
configured platform scheduler.

Design references: Apple's [Creating Launch Daemons and Agents](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)
and [Scheduling Timed Jobs](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html).
