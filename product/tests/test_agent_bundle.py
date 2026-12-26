"""Fictional offline transfers only."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from shared_workspace import agent_bundle as bundle


class Transfer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.a = self.root / "A"
        self.b = self.root / "B"
        self.a.mkdir()
        self.b.mkdir()
        (self.a / "Story.md").write_text(
            "Starling [[B/Sky]] [[Other]] https://private.example"
        )
        (self.b / "Sky.md").write_text("Clouds")
        (self.b / "Moon.bin").write_bytes(b"\0\xff")
        (self.b / ".env").write_text("hidden")
        self.archive = self.root / "Example.bundle.zip"
        self.run_export("create", self.archive, self.a, self.b)
        self.call("open", self.archive)
        self.work = self.root / "left" / "Example" / "work"

    def call(self, action, *args, home="left"):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            bundle.main(
                [action, "Example", *map(str, args), "--home", str(self.root / home)]
            )
        return output.getvalue()

    def run_export(self, action, target, *args):
        preview = self.call(action, *args)
        approval = json.loads(preview[preview.index("{") :])["approval"]
        self.call(action, *args, "--approve", approval, "--output", target)

    def test_transfer(self):
        story = self.work / "Projects/A/Story.md"
        self.assertEqual(
            story.read_text(), "Starling [[../B/Sky.md]] [unavailable] [unavailable]"
        )
        self.assertIn("Clouds", (self.work / "Summary.md").read_text())
        self.assertEqual((self.work / "Projects/B/Moon.bin").read_bytes(), b"\0\xff")
        self.assertFalse((self.work / "Projects/B/.env").exists())
        self.assertIn("Starling", self.call("search", "starling"))
        self.assertIn("left", self.call("activate", "--assign", "Demo"))
        self.call("open", self.archive, home="right")
        story.write_text("Rain")
        (self.work / "Projects/B/Moon.bin").unlink()
        target = self.root / "Next.bundle.zip"
        self.run_export("export", target)
        self.assertFalse(any("Moon" in n for n in bundle.unpack(target)[1]))
        self.assertIn("Resolve", self.call("update", target, home="right"))
        self.assertIn(
            "Starling",
            (self.root / "right/Example/work/Projects/A/Story.md").read_text(),
        )

    def test_merge_and_restore(self):
        self.call("open", self.archive, home="right")
        key = self.call("save").split()[-2]
        story = self.work / "Projects/A/Story.md"
        story.write_text("A change")
        self.assertIn("Story", self.call("compare", key))
        target = self.root / "Next.bundle.zip"
        self.run_export("export", target)
        right = self.root / "right/Example/work"
        sky = right / "Projects/B/Sky.md"
        sky.write_text("Local")
        self.call("update", self.root, home="right")
        self.assertEqual(sky.read_text(), "Local")
        self.assertEqual((right / "Projects/A/Story.md").read_text(), "A change")
        self.call("restore", key)
        self.assertIn("Starling", story.read_text())

    def test_unsafe(self):
        for name in ("../escape", "C:/escape", "/absolute", "a\\b", "a/./b"):
            with self.assertRaises(ValueError):
                bundle.check([name])
        with zipfile.ZipFile(self.archive, "a") as archive:
            archive.writestr("extra", "altered")
        with self.assertRaises(ValueError):
            self.call("open", self.archive, home="right")
        self.assertFalse((self.root / "right/Example").exists())

    def test_summary_and_review_change(self):
        preview = self.call("create", self.a, self.b, "--summary-only")
        report = json.loads(preview[preview.index("{") :])
        self.assertEqual(set(report["files"]), {"Summary.md", "Profile.md", "START.md"})
        (self.a / "Story.md").write_text("New text")
        with self.assertRaises(ValueError):
            self.call(
                "create",
                self.a,
                self.b,
                "--summary-only",
                "--approve",
                report["approval"],
                "--output",
                self.root / "Change.bundle.zip",
            )

    def test_conflict_and_recovery(self):
        self.call("open", self.archive, home="right")
        (self.work / "Projects/B/Sky.md").write_text("From sender")
        target = self.root / "Remote.bundle.zip"
        self.run_export("export", target)
        copy = self.root / "right/Example/work/Projects/B/Sky.md"
        copy.write_text("From recipient")
        self.assertIn("Resolve", self.call("update", target, home="right"))
        self.assertEqual(copy.read_text(), "From recipient")
        self.work.rename(self.work.parent / "pending")
        self.call("activate")
        self.assertEqual((self.work / "Projects/B/Sky.md").read_text(), "From sender")

    def test_service_and_bare_filename(self):
        with contextlib.chdir(self.root):
            self.call("open", self.archive.name, home="right")
            other = self.root / "Inbox"
            other.mkdir()
            (other / self.archive.name).write_bytes(self.archive.read_bytes())
            with self.assertRaises(ValueError):
                self.call("open", self.archive.name, home="third")
        self.assertFalse((self.root / "third/Example").exists())

    def test_history_opt_in_and_profile(self):
        (self.work / "Projects/B/Sky.md").unlink()
        path = self.root / "History.bundle.zip"
        self.run_export("export", path, "--history")
        self.assertTrue(
            any(
                n.startswith("History/") and n.endswith("Sky.md")
                for n in bundle.unpack(path)[1]
            )
        )
        self.call("open", path, home="right")
        preview = json.loads(self.call("export", home="right"))
        self.assertFalse(any("Sky.md" in n for n in preview["files"]))

    def test_plain_guide_and_no_execution(self):
        (self.a / "script.py").write_text("raise RuntimeError()")
        (self.a / "Help.md").write_text("[outside](https://example.org) [[Other/Note]]")
        target = self.root / "Guide.bundle.zip"
        self.run_export("create", target, self.a, "--service", "Calendar")
        with zipfile.ZipFile(target) as archive:
            self.assertIn("Summary.md", archive.read("START.md").decode())
            self.assertNotIn(b"example.org", archive.read("Projects/A/Help.md"))
        self.assertIn("Calendar", self.call("open", target, home="second"))

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            self.call("open", self.archive)
        with self.assertRaises(FileExistsError):
            self.run_export("export", self.archive)

    def test_assignment_activation_recall_and_reopen(self):
        self.call("activate", "--assign", "Demo")
        (self.work / "Memories").mkdir()
        (self.work / "Memories/Seed.md").write_text("moonlight")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            bundle.main(
                [
                    "activate",
                    "Alias",
                    "--assign",
                    "Demo",
                    "--home",
                    str(self.root / "left"),
                ]
            )
        self.assertIn("Project assistant", output.getvalue())
        self.assertTrue(
            (self.work.parent / "index/recall.sqlite3").is_file()
            or "moonlight" in self.call("search", "moonlight")
        )
        self.assertIn("moonlight", self.call("search", "moonlight"))
        self.assertTrue((self.work.parent / "index/recall.sqlite3").is_file())
        self.assertEqual(len((self.work.parent / "log").read_text().splitlines()), 2)

    def test_services_and_attachments(self):
        skills = self.root / "Methods"
        skills.mkdir()
        (skills / "Map.md").write_text("Look up calendar entries")
        path = self.root / "Dropped.bundle.zip"
        self.run_export(
            "create",
            path,
            self.a,
            self.b,
            "--skills",
            skills,
            "--requires",
            "Map.md=Calendar",
        )
        self.assertIn("Calendar", self.call("open", "--attachment", path, home="other"))
        self.assertEqual(
            bundle.unpack(path)[0]["skill_services"], {"Map.md": ["Calendar"]}
        )
        self.assertFalse((self.root / "other/Example/work/Projects/B/.env").exists())

    def test_versions_and_choices(self):
        self.call("open", self.archive, home="right")
        local = self.root / "right/Example/work/Projects/B/Sky.md"
        local.write_text("Keep this")
        sender = self.work / "Projects/B/Sky.md"
        sender.write_text("First")
        self.run_export("export", self.root / "One.bundle.zip")
        sender.write_text("Latest")
        self.run_export("export", self.root / "Two.bundle.zip")
        self.assertIn("Resolve", self.call("update", self.root, home="right"))
        self.call(
            "update", self.root, "--choose", "Projects/B/Sky.md=incoming", home="right"
        )
        self.assertEqual(local.read_text(), "Latest")
        self.assertIn("current", self.call("update", self.root, home="right"))

    def test_missing_base_and_compare(self):
        other = self.root / "Fork.bundle.zip"
        self.run_export("create", other, self.b)
        self.call("open", other, home="right")
        with self.assertRaises(ValueError):
            self.call("update", self.archive, home="right")
        with contextlib.redirect_stdout(io.StringIO()):
            bundle.main(
                [
                    "open",
                    "Branch",
                    str(self.archive),
                    "--home",
                    str(self.root / "right"),
                ]
            )
        self.assertIn("Story.md", self.call("compare", "Branch", home="right"))
        self.call(
            "compare",
            "Branch",
            "--choose",
            "Projects/A/Story.md=incoming",
            home="right",
        )
        self.assertTrue((self.root / "right/Example/work/Projects/A/Story.md").exists())

    def test_recovery_after_work_swap(self):
        folder = self.work.parent
        state = {name: (folder / name).read_text() for name in ("log", "meta", "base")}
        (folder / "transaction").write_text(json.dumps(state))
        self.work.rename(folder / "pending")
        self.work.mkdir()
        (self.work / "partial.md").write_text("temporary")
        (folder / "meta").write_text("unfinished")
        self.call("activate")
        self.assertEqual((folder / "meta").read_text(), state["meta"])
        self.assertTrue((self.work / "Projects/A/Story.md").exists())
        self.assertFalse((self.work / "partial.md").exists())
        self.assertTrue(list(folder.glob("interrupted-*")))

    def test_existing_global_and_project_scopes(self):
        from shared_workspace.recall import recall

        for kind, sub in (("personal", "Notes"), ("project", "Engineering")):
            root = self.root / kind
            (root / sub).mkdir(parents=True)
            (root / sub / "Local.md").write_text("Wren")
            profile = {
                "type": kind,
                "project_folders": [sub] if kind == "project" else [],
            }
            marker = root / ".isolinear-memory.json"
            marker.write_text(json.dumps({"vault_profile": profile}))
            before = bundle.hashes(bundle.scan(root))
            self.assertIn(
                "Wren", str(recall(root, self.root / (kind + "-state"), "Wren"))
            )
            self.assertNotIn("Wren", self.call("search", "Wren"))
            self.assertFalse(
                recall(root, self.root / (kind + "-state"), "Starling")["hits"]
            )
            self.assertEqual(before, bundle.hashes(bundle.scan(root)))

    def test_privacy_and_alias(self):
        (self.a / "More.md").write_text(
            "[[B/Sky|see clouds]] [[Outside|private]] [file](../B/Moon.bin)"
        )
        (self.b / "Local.md").write_text("password=fiction")
        (self.b / "Copy").symlink_to(self.a / "Story.md")
        target = self.root / "Links.bundle.zip"
        self.run_export("create", target, self.a, self.b)
        _, files = bundle.unpack(target)
        self.assertNotIn("Projects/B/Local.md", files)
        self.assertNotIn("Projects/B/Copy", files)
        self.assertIn(b"../B/Sky.md|see clouds", files["Projects/A/More.md"])
        self.assertNotIn(b"Outside", files["Projects/A/More.md"])

    def test_dropped_bytes_and_current_context(self):
        from unittest.mock import patch

        with patch.object(
            sys, "stdin", io.TextIOWrapper(io.BytesIO(self.archive.read_bytes()))
        ):
            loaded = self.call("open", "--attachment", "-", home="drop")
        self.assertIn("Clouds", loaded)
        self.assertIn("Projects/B/Sky.md", loaded)
        self.assertNotIn("[[../B/", (self.work / "Summary.md").read_text())
        self.assertEqual(
            bundle.hashes(bundle.scan(self.work)),
            bundle.hashes(bundle.scan(self.root / "drop/Example/work")),
        )

    def test_binary_and_deletion_resolution(self):
        self.call("open", self.archive, home="guest")
        (self.work / "Projects/B/Moon.bin").write_bytes(b"\x00example")
        (self.work / "Projects/B/Sky.md").unlink()
        target = self.root / "Binary.bundle.zip"
        self.run_export("export", target)
        guest = self.root / "guest/Example/work/Projects/B"
        self.assertIn("Moon.bin", self.call("update", target, home="guest"))
        self.assertTrue((guest / "Sky.md").exists())
        self.call(
            "update",
            target,
            "--choose",
            "Projects/B/Moon.bin=local",
            "--choose",
            "Projects/B/Sky.md=incoming",
            home="guest",
        )
        self.assertFalse((guest / "Sky.md").exists())
        self.assertEqual((guest / "Moon.bin").read_bytes(), b"\0\xff")

    def test_modified_credentials_and_deleted_preview(self):
        (self.work / "Projects/A/Example.md").write_text("token=synthetic")
        (self.work / "Projects/B/Sky.md").unlink()
        report = json.loads(self.call("export", "--history"))
        self.assertTrue(report["excluded"])
        self.assertTrue(
            any(k.endswith("Sky.md") for k in report["recoverable_deletions"])
        )
        self.assertFalse(any(k.endswith("Example.md") for k in report["files"]))
        self.assertEqual(json.loads(self.call("export"))["history"], [])

    def test_install_failure_and_retry(self):
        from unittest.mock import patch

        with (
            patch.object(bundle, "register", side_effect=OSError("Interrupted")),
            self.assertRaises(OSError),
        ):
            self.call("open", self.archive, home="new")
        self.assertFalse((self.root / "new/Example").exists())
        self.call("open", self.archive, home="new")
        self.assertTrue((self.root / "new/Example/work/Summary.md").exists())

    def test_return_uses_the_last_shared_checkpoint(self):
        path = self.work / "Projects/B/Sky.md"
        path.write_text("First shared text")
        initial = self.root / "Outbound.bundle.zip"
        self.run_export("export", initial)
        self.call("open", initial, home="peer")
        remote = self.root / "peer/Example/work/Projects/B/Sky.md"
        remote.write_text("Reviewed edits")
        reply = self.root / "Reply.bundle.zip"
        preview = json.loads(self.call("export", home="peer"))
        self.call(
            "export", "--approve", preview["approval"], "--output", reply, home="peer"
        )
        self.call("update", reply)
        self.assertEqual(path.read_text(), "Reviewed edits")

    def test_removed_note_does_not_remain_in_summary(self):
        (self.work / "Projects/B/Sky.md").unlink()
        result = json.loads(self.call("export"))
        self.assertNotIn("Clouds", result["summary"])
        self.assertNotIn("Projects/B/Sky.md", result["files"])

    def test_packaged_command_success(self):
        import subprocess

        base = Path(__file__).resolve().parents[2]
        candidate = self.root / "local.pyz"
        subprocess.run(
            [sys.executable, base / "scripts/build_product.py", "--output", candidate],
            check=True,
            capture_output=True,
        )
        command = [
            sys.executable,
            candidate,
            "agent-bundle",
            "create",
            "Cloud",
            self.a,
            self.b,
            "--home",
            self.root / "packaged",
        ]
        token = json.loads(subprocess.check_output(command))["approval"]
        path = self.root / "Cloud.bundle.zip"
        subprocess.run(
            [*command, "--approve", token, "--output", path],
            check=True,
            capture_output=True,
        )
        incoming = subprocess.check_output(
            [
                sys.executable,
                candidate,
                "agent-bundle",
                "open",
                "Cloud",
                "--attachment",
                "-",
                "--home",
                self.root / "packaged",
            ],
            input=path.read_bytes(),
        )
        self.assertIn(b"Clouds", incoming)
