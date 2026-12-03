"""Copy the bundled lab programs into the current folder.

  labaiml              copy every program here
  labaiml knn 8        copy only these (by name, part of a name, or number)
  labaiml --list       list the programs
"""
import argparse
import shutil
import sys
from pathlib import Path

PROGRAMS = Path(__file__).parent / "programs"


def all_programs():
    return sorted(
        p for p in PROGRAMS.iterdir()
        if p.is_file() and p.name != "__init__.py" and p.suffix != ".pyc"
    )


def find(name):
    files = all_programs()
    name = name.lower()
    for p in files:
        if name in (p.name.lower(), p.stem.lower()):
            return p
    matches = [p for p in files if p.stem.lower().split("_")[0] == name] or \
              [p for p in files if name in p.name.lower()]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        sys.exit(f"No program matches '{name}'. Run 'labaiml --list' to see them.")
    sys.exit(f"'{name}' matches several programs: " + ", ".join(p.name for p in matches))


def main():
    parser = argparse.ArgumentParser(
        prog="labaiml", description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="programs to copy; leave empty for all")
    parser.add_argument("-l", "--list", action="store_true", help="list the programs")
    args = parser.parse_args()

    if args.list:
        for p in all_programs():
            print(p.name)
        return
    files = [find(n) for n in args.names] if args.names else all_programs()
    for p in files:
        shutil.copy(p, Path.cwd() / p.name)
        print(f"copied {p.name}")


if __name__ == "__main__":
    main()
