"""Build a deterministic, single-directory skill ZIP from a source checkout."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo

import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME = "html-resume-builder"
TREES = ("assets", "examples", "references", "schema", "scripts")


def validate(root):
    lines = (root / "SKILL.md").read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Missing SKILL.md front matter")
    meta = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))
    if not isinstance(meta, dict) or meta.get("name") != NAME:
        raise ValueError(f"Expected skill name {NAME}")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("Invalid skill description")


def build(target):
    validate(ROOT)
    files = [ROOT / name for name in ("LICENSE", "README.md", "SKILL.md")]
    for tree in TREES:
        for path in (ROOT / tree).rglob("*"):
            if path.is_symlink():
                raise ValueError(f"Unexpected symlink: {path}")
            if path.is_file() and not any(
                part.startswith(".") or part == "__pycache__"
                for part in path.relative_to(ROOT).parts
            ):
                files.append(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w") as archive:
        for path in sorted(files):
            entry = ZipInfo(f"{NAME}/{path.relative_to(ROOT).as_posix()}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes())


if __name__ == "__main__":
    output = ROOT / "output" / f"{NAME}.zip"
    build(output)
    print(output)
