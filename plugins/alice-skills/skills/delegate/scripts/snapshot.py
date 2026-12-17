"""Prepare a private review directory without touching Git's index or object store."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def snapshot(name):
    root = Path.cwd()
    if not name or Path(name).name != name or name in (".", ".."):
        raise ValueError("Expected one work directory name")
    spec = Path(".work", name, "spec.md")
    if not spec.is_file() or spec.resolve() != root / spec:
        raise ValueError("Expected an ordinary .work/<name>/spec.md under this project")
    # Read paths from Git but bytes from disk, including staged and unstaged edits.
    paths = subprocess.check_output([
        "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "."
    ])
    folder = Path(tempfile.mkdtemp(prefix="alice-review-")).resolve()
    try:
        copy = folder / "project"
        copy.mkdir()
        for raw in set(paths.split(b"\0")):
            path = Path(os.fsdecode(raw))
            if not raw or {".git", ".work"}.intersection(path.parts):
                continue
            if path.is_absolute() or ".." in path.parts:
                raise ValueError("Unexpected path from Git")
            # Skip missing files, links (including linked parents) and submodules.
            if path.resolve() != root / path or not path.is_file():
                continue
            target = copy / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
        (copy / spec.parent).mkdir(parents=True)
        shutil.copy2(spec, copy / spec)
        return folder
    except BaseException:
        shutil.rmtree(folder)
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Active work name under .work/")
    print(snapshot(parser.parse_args().name))
