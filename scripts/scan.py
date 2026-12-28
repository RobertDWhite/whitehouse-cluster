#!/usr/bin/env python3
"""Fail if tracked files contain private details. Used by CI and the pre-commit hook.

Extra patterns, one regex per line, go in .scan-local. It is ignored by Git
because the patterns themselves would give details away.
"""
import pathlib, re, subprocess, sys

RULES = {
    "private IP": r"\b(?:10\.\d+|192\.168|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d+\.\d+\b",
    "MAC address": r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b",
    "email": r"\b(?!git@)[\w.+-]+@(?!example\.)[\w-]+(?:\.[\w-]+)+\b",
    "internal hostname": r"\b[\w-]+\.(?:internal|lan|local|home)\.[a-z]{2,}(?:\.[a-z]{2,})*\b",
    "encrypted value": r"ENC\[AES256_GCM|BEGIN AGE ENCRYPTED",
    "age key": r"\bage1[a-z0-9]{20,}|AGE-SECRET-KEY",
    "private key": r"BEGIN [A-Z ]*PRIVATE KEY",
    "token": r"\b(?:gh[pousr]_|github_pat_|sk-|xox[abpr]-|AKIA)[\w-]{12,}",
    "image digest": r"@sha256:[0-9a-f]{64}",
}

local = pathlib.Path(".scan-local")
if local.exists():
    for i, line in enumerate(filter(None, map(str.strip, local.read_text().splitlines())), 1):
        RULES[f"local rule {i}"] = f"(?i:{line})"

files = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")
bad = 0
for name in filter(None, files):
    if name == "scripts/scan.py":
        continue
    path = pathlib.Path(name)
    if ".sops." in path.name and path.name != ".sops.yaml":
        print(f"{name}: encrypted files are not published"); bad += 1
    try:
        text = path.read_text()
    except UnicodeDecodeError:
        print(f"{name}: binary file, review by hand"); bad += 1
        continue
    for n, line in enumerate(text.splitlines(), 1):
        for label, pattern in RULES.items():
            if re.search(pattern, line):
                print(f"{name}:{n}: {label}"); bad += 1
print("scan clean" if not bad else f"{bad} problem(s)")
sys.exit(bool(bad))
