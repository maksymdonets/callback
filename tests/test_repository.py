"""Tests that keep the instructions consistent: commands, generated files and references.

python3 -m unittest discover -s tests
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dev"))

import build_commands  # noqa: E402

REPO_PATH = re.compile(r"`((?:playbooks|reference|templates|tools|docs|examples|tests|dev)/[A-Za-z0-9_./-]+)`")
RELATIVE_LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#]+)(?:#[^)]*)?\)")
SKILL_NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
INSTRUCTION_FILES = {"AGENTS.md", "CLAUDE.md", "GEMINI.md"}


def tracked_markdown() -> list[Path]:
    """Markdown files that belong to the repository, leaving out the person's private folder."""
    files = []
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        private = relative.parts[0] == "my" and relative.name != "README.md"
        if not private and ".git" not in relative.parts:
            files.append(path)
    return files


class TestCommands(unittest.TestCase):
    def test_generated_files_are_up_to_date(self) -> None:
        for path, content in build_commands.expected_files().items():
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertTrue(path.exists(), "missing: run python3 dev/build_commands.py")
                self.assertEqual(path.read_text(encoding="utf-8"), content, "stale: run python3 dev/build_commands.py")

    def test_no_leftovers_from_removed_commands(self) -> None:
        leftovers = build_commands.stale_files(build_commands.expected_files())
        self.assertEqual(leftovers, [], "run python3 dev/build_commands.py")

    def test_names_follow_the_agent_skills_format(self) -> None:
        names = [command.name for command in build_commands.COMMANDS]
        self.assertEqual(len(names), len(set(names)), "command names must be unique")
        for command in build_commands.COMMANDS:
            with self.subTest(command=command.name):
                self.assertRegex(command.name, SKILL_NAME)
                self.assertTrue(command.name.startswith(build_commands.PREFIX))
                self.assertLessEqual(len(command.name), 64)
                self.assertLessEqual(len(command.description), 1024)

    def test_every_command_is_listed_for_people_and_for_the_agent(self) -> None:
        for document in ("AGENTS.md", "README.md"):
            text = (ROOT / document).read_text(encoding="utf-8")
            for command in build_commands.COMMANDS:
                with self.subTest(document=document, command=command.name):
                    self.assertIn(f"| `{command.name}` |", text)

    def test_commands_point_to_files_that_exist(self) -> None:
        for command in build_commands.COMMANDS:
            for reference in REPO_PATH.findall(command.body):
                with self.subTest(command=command.name, reference=reference):
                    self.assertTrue((ROOT / reference).exists())

    def test_gemini_commands_are_valid_toml(self) -> None:
        try:
            import tomllib
        except ImportError:  # Python 3.9 and 3.10 have no TOML reader
            self.skipTest("tomllib needs Python 3.11 or newer")
        for command in build_commands.COMMANDS:
            parsed = tomllib.loads(build_commands.gemini_file(command))
            self.assertEqual(parsed["description"], command.summary)
            self.assertEqual(parsed["prompt"].strip(), command.body.strip())


class TestReferences(unittest.TestCase):
    def test_every_path_mentioned_in_the_docs_exists(self) -> None:
        for path in tracked_markdown():
            text = path.read_text(encoding="utf-8")
            for reference in REPO_PATH.findall(text):
                with self.subTest(file=str(path.relative_to(ROOT)), reference=reference):
                    self.assertTrue((ROOT / reference).exists())
            for link in RELATIVE_LINK.findall(text):
                with self.subTest(file=str(path.relative_to(ROOT)), link=link):
                    self.assertTrue((path.parent / link).exists())

    def test_every_playbook_is_reachable_from_the_brief(self) -> None:
        brief = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for playbook in sorted((ROOT / "playbooks").glob("*.md")):
            with self.subTest(playbook=playbook.name):
                self.assertIn(playbook.name, brief)

    def test_the_brief_fits_the_smallest_agent_limit(self) -> None:
        # Codex reads at most 32 KiB of AGENTS.md by default.
        self.assertLess((ROOT / "AGENTS.md").stat().st_size, 32 * 1024)

    def test_instruction_files_exist_only_at_the_root(self) -> None:
        # Agents treat a nested AGENTS.md as instructions for that folder, and
        # some file systems ignore case, so docs/agents.md would count too.
        for path in tracked_markdown():
            if path.parent != ROOT:
                with self.subTest(file=str(path.relative_to(ROOT))):
                    self.assertNotIn(path.name.upper(), {name.upper() for name in INSTRUCTION_FILES})


if __name__ == "__main__":
    unittest.main()
