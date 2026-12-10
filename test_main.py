"""Tests for the dying-phone entry writer."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from main import ENTRY_TEXT, main

EXPECTED = "At 1% my phone texted: 'Charger across the room. Cable frayed through. Goodbye.'"


def test_exact_text() -> None:
    assert ENTRY_TEXT == EXPECTED


def test_gate_length() -> None:
    measured = len(ENTRY_TEXT)
    assert 1 <= measured <= 140, measured
    # UTF-8 bytes stay inside the same 1 to 140 character gate.
    assert 1 <= len(ENTRY_TEXT.encode("utf-8")) <= 140


def test_not_whitespace_and_has_semantics() -> None:
    assert ENTRY_TEXT.strip()
    assert "1%" in ENTRY_TEXT
    assert "\n" not in ENTRY_TEXT


def test_writes_output_file() -> None:
    main()
    written = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == EXPECTED


def test_clean_run_same_invocation() -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).parent / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    written = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert written == EXPECTED
    assert 1 <= len(written) <= 140


if __name__ == "__main__":
    test_exact_text()
    test_gate_length()
    test_not_whitespace_and_has_semantics()
    test_writes_output_file()
    test_clean_run_same_invocation()
    print("all tests passed, length", len(ENTRY_TEXT))
