# Agent Bundle format 1

A .bundle.zip is a standard ZIP with regular files. Use a trusted reader and
verify the sender through the transfer channel. Checksums detect damage. They
do not establish authorship. This format supplies neither encryption nor account
access. The sender chooses a private delivery channel.

| Path | Purpose |
| --- | --- |
| START.md | Instructions for file readers |
| Summary.md | Combined notes and attachment counts |
| Profile.md | Editable name, role and instructions |
| Projects/Name/ | A distinct folder for each selected project |
| Skills/ | Optional written procedures |
| Memories/ | Optional selected memories |
| History/checkpoint/ | Prior contents included by explicit review |
| manifest.json | UTF-8 identity, ancestry, integrity and service metadata |

The manifest has integer format 1. The id is a permanent UUID. Each version
has a fresh UUID and an ordered ancestors list from the first version through
its parent. The files object maps each POSIX relative path except manifest.json
to a lower-case SHA-256 hex digest of its uncompressed bytes. services lists
connection names. skill_services maps a path relative to Skills to its required
service names. Empty requirements support offline use. A summary-only transfer
omits the project trees. Keep all three root Markdown files in UTF-8.

The reader accepts up to 5,000 entries and 128 MiB uncompressed including the
manifest. It rejects traversal, collisions, linked entries, encrypted ZIP entries
and checksum mismatches. The registry is private to the local user. Edit work
only. File snapshots use content-derived keys. Archive versions and checkpoint
keys have distinct purposes. A repeated save of identical files reuses storage.
A task that edits files must call save to preserve its intermediate result.

Folder update considers matching IDs and selects a unique head by ancestry.
Competing heads require explicit selection. Keep local and incoming copies
when a base is missing. File-level merge accepts independent changes. Review
competing edits, remote removals and binary replacements individually.
The private search copy excludes History. A journal supports recovery after
an interrupted directory replacement. Keep one active writer per registration.

## Fictional round trip

Use [the operator guide](../skills/setup-isolinear-memory/Agent_Bundle.md) for
exact review and conflict commands. On two disconnected devices, prepare Kite
and Marsh on the first. Link a flight note to the count in Marsh and attach
a small image. Create Atlas, review it, and transfer the ZIP with removable
storage. On the other device load the ZIP through a compatible chat drop, then
activate Atlas by assignment. Check the included image and find the count
through search. Save a revised count and return a reviewed export. Update the
first copy and compare against its initial checkpoint before restoring. Repeat
using only an extracted read-only copy and START.md for a file-only reader.
