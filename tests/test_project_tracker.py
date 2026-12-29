# Part of a build of Rocky. Original creator: deadpohl,
# original repo: https://github.com/deadpohl/rocky-hexapod
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
"""The project tracker (project/track.py): the real items are consistent, and
the commands write what they say."""
import importlib.util
import shutil
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1] / "project"
spec = importlib.util.spec_from_file_location("track", PROJECT / "track.py")
track = importlib.util.module_from_spec(spec)
spec.loader.exec_module(track)


@pytest.fixture
def root(tmp_path):
    shutil.copytree(PROJECT / "templates", tmp_path / "templates")
    return tmp_path


def test_real_tracker_is_consistent():
    assert track.check(PROJECT) == []


def test_new_log_and_status(root):
    assert track.main(["new", "FT", "Voice volume", "--phase", "7", "--who", "A"], root) == 0
    assert track.main(["new", "FT", "Second one", "--phase", "7", "--who", "A"], root) == 0
    assert track.main(["log", "FT-001", "Tried a | b", "--who", "B"], root) == 0
    assert track.main(["status", "FT-001", "Active", "--who", "B"], root) == 0
    item = track.find(root, "FT-001")
    assert item["status"] == "Active" and item["branch"] == "ft/FT-001-voice-volume"
    assert [row[2] for row in item["log"]] == ["Created the item.", "Tried a \\| b", "Status: Planned to Active."]
    assert track.find(root, "FT-002")["title"] == "Second one"
    assert "Tried a" in (root / "LOG.md").read_text(encoding="utf-8")
    assert track.check(root) == []


def test_check_finds_problems(root):
    track.main(["new", "HW", "Thing", "--phase", "1", "--who", "A"], root)
    path = root / "hardware" / "HW-001-thing" / "README.md"
    path.write_text(path.read_text(encoding="utf-8").replace("needs: -", "needs: HW-099"), encoding="utf-8")
    found = "\n".join(track.check(root))
    assert "HW-099" in found and "TRACKER.md is out of date" in found


def test_bad_status_changes_nothing(root):
    track.main(["new", "HW", "Thing", "--phase", "1", "--who", "A"], root)
    before = track.find(root, "HW-001")["text"]
    assert track.main(["status", "HW-001", "Finished", "--who", "A"], root) == 1
    assert track.find(root, "HW-001")["text"] == before
