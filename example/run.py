#!/usr/bin/env python3
"""Plays the whole example, from research notes to "nothing open", in a temporary copy of this folder.

    python example/run.py
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
FUNNEL = HERE.parent / "skills/research-funnel/scripts/funnel.py"

COMMANDS = """
init
freeze research/shop-api.md
steps add steps.json
cards add cards.json
check
cards list
start S1
close S1 close-too-early.json
close S1 close-S1.json
start S2
gaps
close S2 close-S2.json
start S3
steps list
close S3 close-S3.json
gaps
status
"""

sys.stdout.reconfigure(encoding="utf-8")
with tempfile.TemporaryDirectory() as tmp:
    work = pathlib.Path(tmp).resolve() / "example"
    shutil.copytree(HERE, work, ignore=shutil.ignore_patterns(".funnel", "__pycache__"))
    for command in COMMANDS.split("\n")[1:-1]:
        print(f"\n$ funnel {command}")
        done = subprocess.run([sys.executable, str(FUNNEL), *command.split()], cwd=work, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        print(done.stdout.replace(str(work) + os.sep, "example/"), end="")
        if done.returncode and command != "gaps" and "too-early" not in command:  # gaps says 1 while a must-card is open
            sys.exit(done.returncode)
