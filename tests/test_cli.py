"""Integration tests for the command-line interface."""

import subprocess
import sys
import xml.etree.ElementTree as ET


def run_cli(source):
    """Execute the translator with standard input."""
    return subprocess.run(
        [sys.executable, "-m", "src.main"],
        input=source,
        capture_output=True,
        text=True,
        check=False,
    )


def test_successful_execution():
    """Check successful XML output."""
    result = run_cli("struct {port = 8080}")

    assert result.returncode == 0
    assert result.stderr == ""

    root = ET.fromstring(result.stdout)
    assert root.findtext("port") == "8080"


def test_syntax_error():
    """Check syntax error reporting."""
    result = run_cli("struct {port = }")

    assert result.returncode == 1
    assert "Syntax error" in result.stderr
    assert result.stdout == ""


def test_evaluation_error():
    """Check evaluation error reporting."""
    result = run_cli("[+ unknown 5]")

    assert result.returncode == 1
    assert "Evaluation error" in result.stderr
    assert result.stdout == ""
