import argparse
import shutil
from pathlib import Path
import sys

def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Recursively copies and sorts files by extension.")
    parser.add_argument("source", type=Path, help="Path to the source directory")
    parser.add_argument("destination", type=Path, nargs="?", default=Path("dist"), help="Path to the destination directory (default: dist)")
    return parser.parse_args()

def recursive_copy(src: Path, dst: Path):
    """Recursively copies files to the destination directory."""
    try:
        for item in src.iterdir():
            if item.is_dir():
                recursive_copy(item, dst)
            elif item.is_file():
                try:
                    extension = item.suffix[1:] if item.suffix else "no_extension"
                    target_dir = dst / extension
                    target_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(item, target_dir / item.name)
                    print(f"Copied: {item.name} -> {target_dir}")
                except Exception as e:
                    print(f"Error copying file {item}: {e}")
    except PermissionError:
        print(f"Access denied: {src}")
    except Exception as e:
        print(f"Error accessing directory {src}: {e}")

def main():
    args = parse_arguments()
    
    if not args.source.exists():
        print(f"Error: Source directory '{args.source}' does not exist.")
        sys.exit(1)
        
    if not args.source.is_dir():
        print(f"Error: '{args.source}' is not a directory.")
        sys.exit(1)

    print(f"Starting copy from '{args.source}' to '{args.destination}'...")
    recursive_copy(args.source, args.destination)
    print("Done.")

if __name__ == "__main__":
    main()