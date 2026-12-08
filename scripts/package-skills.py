"""Quarto post-render step: zip each skill in skills/ into <output>/downloads/<name>.zip.

The zip holds the skill folder at its root (e.g. fair-assessment/SKILL.md), which is the
layout Claude.ai and other agents expect when a skill is uploaded or unpacked.
"""
import os
import pathlib
import zipfile

root = pathlib.Path(__file__).resolve().parent.parent
out_dir = root / os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site") / "downloads"
out_dir.mkdir(parents=True, exist_ok=True)

for skill in sorted((root / "skills").iterdir()):
    if not (skill / "SKILL.md").is_file():
        continue
    target = out_dir / f"{skill.name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(skill.parent))
    print(f"packaged {target.relative_to(root)}")
