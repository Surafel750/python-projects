"""Auto-organizes files in a directory by their extension."""
import shutil
from pathlib import Path

EXTENSION_MAP = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'],
    'Videos': ['.mp4', '.mov', '.avi', '.mkv'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac'],
    'Archives': ['.zip', '.tar', '.gz', '.rar'],
    'Code': ['.py', '.js', '.ts', '.html', '.css', '.json'],
}


def organize(directory: str) -> None:
    target = Path(directory)
    if not target.is_dir():
        print(f"Error: '{directory}' is not a valid directory.")
        return

    moved = 0
    for file in target.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            folder_name = next(
                (k for k, exts in EXTENSION_MAP.items() if ext in exts),
                'Others'
            )
            dest = target / folder_name
            dest.mkdir(exist_ok=True)
            shutil.move(str(file), dest / file.name)
            print(f"Moved: {file.name} → {folder_name}/")
            moved += 1

    print(f"\nDone! Organized {moved} file(s).")


if __name__ == '__main__':
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else '.'
    organize(path)
