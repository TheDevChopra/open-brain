#!/usr/bin/env python3
"""Checks for community content. Runs on every pull request.

- Markdown in content folders needs frontmatter with title, tags and authors.
- No files over 1 MB, no binaries outside assets/.
- No secrets (API keys, tokens, private keys).
Pass file paths to check only those; with no arguments every content file is checked.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ("knowledge/", "ideas/", "projects/", "prompts/", "tools/", "learn/", "showcase/")
SECRETS = [
    r"AKIA[0-9A-Z]{16}", r"sk-[A-Za-z0-9_-]{20,}", r"sk-ant-[A-Za-z0-9_-]{20,}", r"ghp_[A-Za-z0-9]{30,}",
    r"github_pat_[A-Za-z0-9_]{30,}", r"xox[baprs]-[A-Za-z0-9-]{10,}", r"AIza[0-9A-Za-z_-]{35}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
]
TEXT = {".md", ".txt", ".json", ".yml", ".yaml", ".csv"}

def check(path: Path):
    rel = path.relative_to(ROOT).as_posix()
    errs = []
    if path.stat().st_size > 1_000_000:
        errs.append("file is over 1 MB")
    if path.suffix.lower() not in TEXT and not rel.startswith("assets/"):
        errs.append("binary files go in assets/")
        return errs
    text = path.read_text(errors="replace")
    if any(re.search(pat, text) for pat in SECRETS):
        errs.append("looks like it contains a secret; remove it and rotate the key")
    if rel.endswith(".md") and rel.startswith(CONTENT) and not rel.endswith("README.md"):
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errs.append("needs frontmatter (copy a file from templates/)")
        else:
            for key in ("title", "tags", "authors"):
                if not re.search(rf"^{key}:\s*\S", m.group(1), re.M):
                    errs.append(f"frontmatter needs '{key}'")
    return errs

def main():
    paths = [ROOT / p for p in sys.argv[1:]] if len(sys.argv) > 1 else [
        p for d in CONTENT for p in (ROOT / d).rglob("*") if p.is_file()]
    failed = 0
    for p in paths:
        if not p.exists():
            continue  # deleted in this PR
        for e in check(p):
            print(f"{p.relative_to(ROOT)}: {e}"); failed += 1
    print(f"checked {len(paths)} files, {failed} problems")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
