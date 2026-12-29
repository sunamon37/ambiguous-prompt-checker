#!/usr/bin/env python3
"""Check an AGENTS.md for missing sections coding agents need.

Usage:
  python3 agents_md_checker.py [path/to/AGENTS.md]
Exit code 1 means required sections are missing.
"""
import sys, pathlib

REQUIRED = {
    "setup": ["setup", "install", "build"],
    "test": ["test", "verify", "lint"],
    "boundaries": ["do not", "never", "must not", "boundar"],
    "style": ["style", "format", "convention"],
    "done": ["done", "complete", "acceptance", "definition of done"],
}

def check(text):
    low = text.lower()
    return [name for name, keys in REQUIRED.items() if not any(k in low for k in keys)]

def main():
    path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "AGENTS.md")
    if not path.exists():
        print(f"MISSING FILE: {path} not found. Coding agents have no project instructions.")
        return 1
    missing = check(path.read_text(encoding="utf-8", errors="replace"))
    if missing:
        print("Missing sections: " + ", ".join(missing))
        print("Add setup/test commands, boundaries, style, and a definition of done.")
        return 1
    print("OK: all required sections present.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
