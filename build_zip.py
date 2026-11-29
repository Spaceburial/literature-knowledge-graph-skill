#!/usr/bin/env python3
"""Build the submission archive with explicit unix modes.

Windows/MSYS `zip` records whatever mode the host happens to report; the platform unpacks the
archive and then runs `bash run.sh`, so the two shell entry points must be 0755 inside the zip
regardless of the host. Every other member is 0644.
"""
import os
import sys
import zipfile

SRC = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "literature-knowledge-graph")
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "literature-knowledge-graph-skill.zip")
ROOT = os.path.basename(SRC)
SKIP_DIRS = {"__pycache__", ".git"}

members = []
for base, dirs, files in os.walk(SRC):
    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
    for name in sorted(files):
        if name.endswith(".pyc"):
            continue
        full = os.path.join(base, name)
        rel = os.path.relpath(full, SRC).replace(os.sep, "/")
        members.append((full, rel))

if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as z:
    dirs_written = set()
    for full, rel in members:
        parts = rel.split("/")[:-1]
        for i in range(len(parts)):
            d = "/".join(parts[: i + 1])
            if d not in dirs_written:
                info = zipfile.ZipInfo(ROOT + "/" + d + "/")
                info.external_attr = (0o40755 << 16) | 0x10
                info.create_system = 3
                z.writestr(info, "")
                dirs_written.add(d)
        info = zipfile.ZipInfo(ROOT + "/" + rel)
        mode = 0o755 if rel.endswith(".sh") else 0o644
        info.external_attr = (0o100000 | mode) << 16
        info.create_system = 3
        info.compress_type = zipfile.ZIP_DEFLATED
        with open(full, "rb") as f:
            z.writestr(info, f.read())

print(f"[zip] {OUT}")
print(f"[zip] members={len(members)} size={os.path.getsize(OUT)}")
for full, rel in members:
    if rel.endswith(".sh"):
        with zipfile.ZipFile(OUT) as z:
            info = z.getinfo(ROOT + "/" + rel)
            print(f"[zip] mode {oct((info.external_attr >> 16) & 0o777)} {rel}")
