"""Self-check tests for Week 0.

These are deliberately lenient: they only check that hello.py runs and
that its output mentions Python version info and a 4-digit year (the date).
"""

import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HELLO = os.path.join(HERE, "..", "hello.py")


def run_hello():
    return subprocess.run(
        [sys.executable, HELLO],
        capture_output=True,
        text=True,
        timeout=30,
    )


def test_hello_runs_without_error():
    result = run_hello()
    assert result.returncode == 0, f"hello.py failed: {result.stderr}"


def test_hello_prints_something():
    result = run_hello()
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    assert len(lines) >= 2, "Expected at least a name line and a version/date line"


def test_hello_mentions_python_version():
    result = run_hello()
    # A version number like 3.12.4 appears in sys.version output.
    assert re.search(r"\b3\.\d+\.\d+\b", result.stdout), (
        "Output should include the Python version, e.g. 3.12.4"
    )


def test_hello_mentions_a_year():
    result = run_hello()
    assert re.search(r"\b(19|20)\d{2}\b", result.stdout), (
        "Output should include today's date with a 4-digit year"
    )
