#!/usr/bin/env python3
"""Prepare a private review snapshot without touching Git's index or object store."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def snapshot(name: str, root_dir: str = ".") -> Path:
    root = Path(root_dir).resolve()
    if not name or Path(name).name != name or name in (".", "..") or "/" in name or "\\" in name:
        raise ValueError("Expected one work directory name without path separators")

    spec_rel = Path(".work", name, "spec.md")
    spec_src = root / spec_rel
    if spec_src.is_symlink() or not spec_src.is_file() or spec_src.resolve() != spec_src:
        raise ValueError(f"Expected an ordinary {spec_rel} under {root}")

    git_env_scrub = {
        "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR",
    }
    clean_env = {k: v for k, v in os.environ.items() if k not in git_env_scrub}
    # Read paths from Git (tracked + unignored untracked) but copy bytes from disk
    # so staged and unstaged edits are included without touching Git's index or objects.
    try:
        paths = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "."],
            cwd=root,
            env=clean_env,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"git ls-files failed in {root}: {detail}") from exc

    folder = Path(tempfile.mkdtemp(prefix="alice-review-")).resolve()
    try:
        copy = folder / "project"
        copy.mkdir()
        for raw in sorted(set(paths.split(b"\0"))):
            if not raw:
                continue
            rel = Path(os.fsdecode(raw))
            if ".git" in rel.parts or rel.parts[0] == ".work":
                continue
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError(f"Unexpected path from Git: {rel}")
            src = root / rel
            # Skip deleted tracked files, symlinks (including symlinked parents), and submodules.
            if src.is_symlink() or not src.is_file() or src.resolve() != src:
                continue
            dst = copy / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

        dst_spec = copy / spec_rel
        dst_spec.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(spec_src, dst_spec)
        return folder
    except BaseException:
        shutil.rmtree(folder, ignore_errors=True)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Active work directory name under .work/")
    parser.add_argument(
        "--root",
        default=".",
        help="Project root directory (defaults to current working directory)",
    )
    args = parser.parse_args(argv)
    try:
        print(snapshot(args.name, args.root))
    except (ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
