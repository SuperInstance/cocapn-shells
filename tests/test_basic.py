"""Regression tests for the shell demo entry points and FluxShell behaviour.

Covers the CI failure that motivated this suite: `python demo.py` failed
because demo.py did not exist, and `cocapn_shells_flux.main` (referenced by
`__main__.py` and pyproject's `cocapn-shells` console script) did not exist.
"""
import subprocess
import sys
from pathlib import Path

import cocapn_shells_flux
from cocapn_shells_flux import FluxShell, LEVELS, main

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_flux_module_exports_main():
    """pyproject `[project.scripts]` and `__main__.py` depend on this symbol."""
    assert callable(cocapn_shells_flux.main)


def test_main_demo_runs_and_returns_zero(capsys):
    assert main() == 0
    out = capsys.readouterr().out
    assert "=== FLUX Shell Demo ===" in out
    assert "RESTORED" in out


def test_demo_py_script_runs_under_python():
    """CI runs `python demo.py` verbatim; this guards that exact path."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "=== FLUX Shell Demo ===" in result.stdout


def test_gain_xp_levels_up():
    shell = FluxShell.spawn("Testee")
    assert shell.level == LEVELS[0]
    shell.gain_xp(1500, quest="cross the threshold")
    assert shell.level == LEVELS[1]  # Sailor at 1000 XP
    shell.gain_xp(4000)
    assert shell.level == LEVELS[2]  # Officer at 5000 XP


def test_progressive_disclosure_masks_registers():
    shell = FluxShell.spawn("Testee")
    shell.gain_xp(500)
    recruit = shell.disclose("Recruit")
    admiral = shell.disclose("Admiral")
    assert len(recruit.get("registers", {})) <= len(admiral.get("registers", {}))
    assert "raw_regs" in admiral
    assert "raw_regs" not in recruit


def test_snapshot_restore_round_trip():
    shell = FluxShell.spawn("Roundtrip", class_="scout")
    shell.add_item("spell:baton_pass")
    shell.gain_xp(1200, quest="round trip")
    restored = FluxShell.restore(shell.snapshot())
    assert restored.name == shell.name
    assert restored.level == shell.level
    assert restored.xp == shell.xp
    assert restored.capabilities == shell.capabilities
