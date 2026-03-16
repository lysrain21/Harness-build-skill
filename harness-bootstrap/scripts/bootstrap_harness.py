#!/usr/bin/env python3
"""Copy a Harness template into a target directory and replace fixed placeholders."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

TEMPLATES = ("software", "research", "general")
PLACEHOLDER_PROJECT_NAME = "__PROJECT_NAME__"
PLACEHOLDER_TEMPLATE_NAME = "__TEMPLATE_NAME__"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Bootstrap a Harness scaffold into a target directory.",
    )
    parser.add_argument(
        "--template",
        required=True,
        choices=TEMPLATES,
        help="Template to copy.",
    )
    parser.add_argument(
        "--target",
        required=True,
        help="Destination directory for the scaffold.",
    )
    parser.add_argument(
        "--project-name",
        required=True,
        help="Project name used for fixed placeholder replacement.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Allow overwriting existing scaffold files in the target directory.",
    )
    return parser.parse_args()


def template_root(template: str) -> Path:
    root = Path(__file__).resolve().parents[1] / "assets" / "templates" / template
    if not root.is_dir():
        raise FileNotFoundError(f"Template directory not found: {root}")
    return root


def ensure_target_directory(target: Path, overwrite: bool) -> None:
    if target.exists() and not target.is_dir():
        raise NotADirectoryError(f"Target path is not a directory: {target}")

    if not target.exists():
        target.mkdir(parents=True)
        return

    if overwrite:
        return

    if any(target.iterdir()):
        raise FileExistsError(
            f"Target directory is not empty: {target}. Re-run with --overwrite to allow merging.",
        )


def copy_template(source: Path, target: Path, overwrite: bool) -> list[Path]:
    copied_files: list[Path] = []

    for path in sorted(source.rglob("*")):
        relative_path = path.relative_to(source)
        destination = target / relative_path

        if path.is_dir():
            destination.mkdir(parents=True, exist_ok=True)
            continue

        if destination.exists() and not overwrite:
            raise FileExistsError(
                f"Refusing to overwrite existing file: {destination}. Re-run with --overwrite if intended.",
            )

        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)
        copied_files.append(destination)

    return copied_files


def replace_placeholders(paths: list[Path], project_name: str, template: str) -> int:
    replacements = {
        PLACEHOLDER_PROJECT_NAME: project_name,
        PLACEHOLDER_TEMPLATE_NAME: template,
    }
    updated_files = 0

    for path in paths:
        try:
            original_text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        updated_text = original_text
        for placeholder, value in replacements.items():
            updated_text = updated_text.replace(placeholder, value)

        if updated_text == original_text:
            continue

        path.write_text(updated_text, encoding="utf-8")
        updated_files += 1

    return updated_files


def main() -> int:
    args = parse_args()
    source = template_root(args.template)
    target = Path(args.target).expanduser().resolve()

    ensure_target_directory(target, args.overwrite)
    copied_files = copy_template(source, target, args.overwrite)
    updated_files = replace_placeholders(copied_files, args.project_name, args.template)

    print(f"Template: {args.template}")
    print(f"Target: {target}")
    print(f"Copied files: {len(copied_files)}")
    print(f"Text files updated: {updated_files}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:  # pragma: no cover - CLI error path
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
