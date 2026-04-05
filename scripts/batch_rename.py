"""Batch rename files using patterns, numbering, or case changes."""
import sys
import re
from pathlib import Path


def preview(old: Path, new: Path) -> None:
    print(f"  {old.name}  →  {new.name}")


def batch_rename(
    directory: str,
    pattern: str = '',
    replacement: str = '',
    prefix: str = '',
    suffix: str = '',
    start: int = 1,
    padding: int = 3,
    case: str = '',
    extension: str = '',
    dry_run: bool = True,
) -> None:
    dir_path = Path(directory)
    files = sorted([f for f in dir_path.iterdir() if f.is_file()])

    print(f"\n{'DRY RUN — ' if dry_run else ''}Renaming {len(files)} file(s) in {dir_path}\n")

    for i, file in enumerate(files, start=start):
        stem = file.stem
        ext = extension if extension else file.suffix

        if pattern:
            stem = re.sub(pattern, replacement, stem)
        if case == 'lower':
            stem = stem.lower()
        elif case == 'upper':
            stem = stem.upper()
        elif case == 'title':
            stem = stem.title()
        elif case == 'snake':
            stem = re.sub(r'\s+', '_', stem).lower()

        num = str(i).zfill(padding)
        new_stem = f"{prefix}{num}_{stem}{suffix}" if prefix or suffix else stem
        new_name = dir_path / f"{new_stem}{ext}"

        preview(file, new_name)
        if not dry_run and new_name != file:
            file.rename(new_name)

    if dry_run:
        print("\n  ⚠️  Dry run — no files changed. Add --apply to rename.")
    else:
        print(f"\n  ✅ Renamed {len(files)} file(s).")


if __name__ == '__main__':
    directory = sys.argv[1] if len(sys.argv) > 1 else '.'
    apply = '--apply' in sys.argv
    prefix = next((sys.argv[i+1] for i, a in enumerate(sys.argv) if a == '--prefix'), '')
    batch_rename(directory, prefix=prefix, dry_run=not apply)
