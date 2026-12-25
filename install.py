"""Install a local copy of the bundled skill without network access."""
import argparse
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent / "skills" / "replica"
PATHS = dict.fromkeys(("shared", "codex", "antigravity", "gemini", "copilot"), ".agents/skills")
PATHS["claude"] = ".claude/skills"


def install(source, parent, check=False):
    target = parent / "replica"
    if source in target.resolve().parents:
        raise ValueError("Choose a destination outside the bundled skill.")
    if not (source / "SKILL.md").is_file():
        raise ValueError("Missing skills/replica/SKILL.md. Extract the complete repository first.")
    if target.is_symlink():
        raise ValueError(f"Refusing to modify a linked skill at {target}")
    if target.exists():
        for item in source.rglob("*"):
            if "__pycache__" in item.parts or item.suffix == ".pyc":
                continue
            dest = target / item.relative_to(source)
            if item.is_file() and (not dest.is_file() or dest.read_bytes() != item.read_bytes()):
                raise ValueError(f"Different or incomplete skill at {target}. Back it up outside the skills directory before reinstalling.")
        print(f"Verified {target}")
    elif check:
        raise ValueError(f"Missing {target}")
    else:
        parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"Installed {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=sorted(PATHS), default="shared")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--project", type=Path, help="existing project directory instead of your home")
    group.add_argument("--dest", type=Path, help="custom skills directory, excluding the replica folder")
    parser.add_argument("--check", action="store_true", help="verify bundled files without writing")
    args = parser.parse_args()
    try:
        base = args.project.expanduser().resolve() if args.project else Path.home()
        if not base.is_dir():
            raise ValueError(f"Project directory does not exist: {base}")
        parent = args.dest.expanduser().resolve() if args.dest else base / PATHS[args.agent]
        install(SOURCE, parent, args.check)
    except (OSError, ValueError) as error:
        print(f"Replica: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
