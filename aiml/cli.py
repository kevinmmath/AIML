"""Command line tool to list, copy, print or run the bundled lab programs."""
import argparse
import runpy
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
    """Match by full name, name without extension, number or any part, e.g. 'knn' or '5'."""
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
        sys.exit(f"No program matches '{name}'. Run 'aiml list' to see them.")
    sys.exit(f"'{name}' matches several programs: " + ", ".join(p.name for p in matches))


def main():
    parser = argparse.ArgumentParser(prog="aiml", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="list the programs")
    get = sub.add_parser("get", help="copy programs into a folder (default: current folder)")
    get.add_argument("names", nargs="*", help="programs to copy; leave empty for all")
    get.add_argument("-o", "--out", default=".", help="destination folder")
    show = sub.add_parser("show", help="print a program's code")
    show.add_argument("name")
    run = sub.add_parser("run", help="run a program")
    run.add_argument("name")
    args = parser.parse_args()

    if args.cmd == "list":
        for p in all_programs():
            print(p.name)
    elif args.cmd == "get":
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        files = [find(n) for n in args.names] if args.names else all_programs()
        for p in files:
            shutil.copy(p, out / p.name)
            print(f"copied {p.name} -> {out / p.name}")
    elif args.cmd == "show":
        print(find(args.name).read_text(encoding="utf-8"))
    elif args.cmd == "run":
        path = find(args.name)
        sys.argv = [str(path)]
        runpy.run_path(str(path), run_name="__main__")


if __name__ == "__main__":
    main()
