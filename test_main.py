# SPDX-License-Identifier: MIT
"""Gate checks: one line, 1-140 chars, written where the harness looks."""

import os
import subprocess
import sys
import tempfile

from main import LINE


def test_line_fits_gate():
    assert 1 <= len(LINE) <= 140
    assert LINE.strip() == LINE
    assert "\n" not in LINE


def test_line_is_on_subject():
    low = LINE.lower()
    assert "auto-reply" in low
    assert "quit" in low
    assert "ai" in low


def test_program_writes_entry_txt():
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run(
            [sys.executable, "-P", "-s", "main.py"],
            check=True,
            env=env,
            cwd=os.path.dirname(os.path.abspath(__file__)),
        )
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            assert f.read() == LINE


if __name__ == "__main__":
    test_line_fits_gate()
    test_line_is_on_subject()
    test_program_writes_entry_txt()
    print(f"ok: {len(LINE)} chars")
    print(LINE)
