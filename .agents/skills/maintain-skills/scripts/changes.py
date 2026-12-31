#!/usr/bin/env python3
"""Show upstream diffs for local skills without updating their source maps."""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


SKILL = Path(__file__).resolve().parents[1]
ROOT = SKILL.parents[2]
COLLECTION = ROOT / "skills"
SOURCE_MAPS = SKILL / "references"


def inventory(include_local=False):
    skills = {}
    maps = {}
    directories = set()
    roots = [(COLLECTION, "*/*")]
    if include_local:
        roots.append((SKILL.parent, "*"))
    for root, pattern in roots:
        directories.update(root.glob(pattern))
        for path in sorted(root.rglob("SKILL.md")):
            if path.parent not in directories:
                raise ValueError(
                    f"{path.relative_to(ROOT)}: expected skills/<category>/<skill>/SKILL.md "
                    "or .agents/skills/<skill>/SKILL.md"
                )
            name = path.parent.name
            if name in skills:
                raise ValueError(
                    f"duplicate skill name {name}: {skills[name].relative_to(ROOT)} "
                    f"and {path.relative_to(ROOT)}"
                )
            skills[name] = path
            if root == COLLECTION:
                maps[name] = SOURCE_MAPS / path.parent.relative_to(root).with_suffix(".md")
    if not maps:
        raise ValueError("no skills found under skills/<category>/<skill>/")
    return skills, maps, directories


def sources(path):
    text = path.read_text(encoding="utf-8")
    sections = {}
    for block in text.split("\n## ")[1:]:
        heading, _, body = block.partition("\n")
        if not body.strip():
            raise ValueError(f"empty section: {heading}")
        if heading in sections:
            raise ValueError(f"duplicate section: {heading}")
        sections[heading] = body
    expected = ["Sources"] + [name for name in ("Overrides", "Additions") if name in sections]
    if list(sections) != expected:
        raise ValueError("expected Sources, then optional Overrides and Additions")

    groups = []
    for line in sections["Sources"].splitlines():
        if not line.strip():
            continue
        link = re.fullmatch(r"\[([\w.-]+/[\w.-]+)\]\(https://github.com/\1/tree/([0-9a-f]{40})\)", line)
        entry = re.match(r"- `([\w./-]+)`(?: |$)", line)
        if link:
            paths = []
            groups.append((link[1], link[2], paths))
        elif entry and groups:
            paths.append(entry[1])
        else:
            raise ValueError(f"invalid source: {line}")
    if any(not paths for _, _, paths in groups):
        raise ValueError("each repository needs at least one source path")
    return groups


def compare(repo, groups):
    with TemporaryDirectory() as directory:
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=directory, text=True)

        git("init", "--bare", "--quiet")
        url = f"https://github.com/{repo}.git"
        git("fetch", "--quiet", "--depth=1", "--no-tags", url, "HEAD")
        head = git("rev-parse", "FETCH_HEAD").strip()
        previous = {sha for _, sha, _ in groups} - {head}
        if previous:
            git("fetch", "--quiet", "--depth=1", "--no-tags", url, *sorted(previous))
        print(f"{repo} at {head}")
        for name, sha, paths in groups:
            for path in paths:
                git("cat-file", "-e", f"{sha}:{path}")
            patch = git("diff", "--no-color", "--no-ext-diff", "--no-textconv", sha, head, "--", *paths)
            if patch:
                print(f"\n{name} since {sha}\n{patch}")
            else:
                print(f"  {name}: unchanged")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", nargs="*", help="local skill names (default: all)")
    args = parser.parse_args()
    try:
        _, maps, _ = inventory()
    except ValueError as error:
        parser.error(str(error))
    names = maps.keys()
    selected = set(args.skills) or names
    if selected - names:
        parser.error(f"available skills: {', '.join(sorted(names))}")

    failed = False
    repos = {}
    for name in sorted(selected):
        try:
            for repo, sha, paths in sources(maps[name]):
                repos.setdefault(repo, []).append((name, sha, paths))
        except (OSError, ValueError) as error:
            print(f"{name}: cannot read source map: {error}", file=sys.stderr)
            failed = True
    for repo, groups in repos.items():
        try:
            compare(repo, groups)
        except (OSError, subprocess.CalledProcessError) as error:
            print(f"{repo}: comparison incomplete: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
