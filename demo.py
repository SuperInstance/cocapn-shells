#!/usr/bin/env python3
"""demo.py — CI demo entry point (`python demo.py`).

Runs the FLUX v3 agent-shell demo: spawn a shell, award XP, exercise
progressive disclosure, and prove SNAPSHOT/RESTORE round-trips.
"""
from cocapn_shells_flux import main

if __name__ == "__main__":
    raise SystemExit(main())
