"""Publish the skills in `skills/` as raw files and one zip per skill.

After the build, every file under `skills/<name>/` is copied to
`<site>/skills/<name>/` unchanged, so an agent can read it from a plain URL,
and `<site>/skills/<name>.zip` holds the whole folder for download.
The pages under docs/starter-kit/skills/ show the same files through
snippets, so the repository folder stays the only copy.
"""
from __future__ import annotations

import shutil
import zipfile
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "skills"
SKIP = {"__pycache__", ".DS_Store"}


def on_post_build(config, **kwargs):
    out = Path(config["site_dir"]) / "skills"
    if out.exists():
        shutil.rmtree(out)
    for skill in sorted(p for p in SRC.iterdir() if p.is_dir()):
        files = [f for f in sorted(skill.rglob("*"))
                 if f.is_file() and not SKIP.intersection(f.parts)]
        out.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(out / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                rel = f.relative_to(SRC)
                target = out / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, target)
                zf.write(f, rel.as_posix())
