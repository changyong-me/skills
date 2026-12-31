"""Generate and check skill metadata using the Python standard library."""

import argparse
import json
import re
import sys
from functools import cache
from pathlib import Path
from runpy import run_path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
COLLECTION = ROOT / "skills"
LOCAL = ROOT / ".agents/skills"
MAINTENANCE = LOCAL / "maintain-skills"
KEBAB = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def frontmatter(text):
    """Read this repo's flat, single-line YAML fields."""
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("delimit frontmatter with --- on separate lines")
    fields = {}
    for line in lines[1 : lines.index("---", 1)]:
        if not line.strip() or line.startswith("#"):
            continue
        key, sep, value = line.partition(": ")
        if not sep or key not in {"name", "description", "disable-model-invocation"}:
            raise ValueError(f"unsupported frontmatter field or format: {line}")
        if key in fields:
            raise ValueError(f"duplicate field: {key}")
        value = value.strip()
        if key == "disable-model-invocation":
            if value not in ("true", "false"):
                raise ValueError(f"{key} must be true or false")
            value = value == "true"
        elif value.startswith('"'):
            value = json.loads(value)
        elif re.fullmatch(r"'(?:[^']|'')*'", value):
            value = value[1:-1].replace("''", "'")
        elif not value or not value[0].isalnum() or ": " in value or " #" in value:
            raise ValueError(f"use a plain or double-quoted string for {key}")
        fields[key] = value
    return fields


def render(path):
    fields = frontmatter(path.read_text(encoding="utf-8"))
    name = path.parent.name
    if not KEBAB.fullmatch(name) or fields.get("name") != name:
        raise ValueError(f"name must match the kebab-case directory name ({name})")

    manual = fields.get("disable-model-invocation", False)
    description = fields.get("description", "")
    if not description.endswith(".") or len(description.splitlines()) != 1:
        raise ValueError("description must be one line ending in a period")
    summary, separator, trigger = description[:-1].partition(". Use when ")
    if not summary.strip():
        raise ValueError("missing description summary")
    if manual and separator:
        raise ValueError("omit the trigger for user-invoked skills")
    if not manual and not trigger.strip():
        raise ValueError("expected description: <summary>. Use when <trigger>.")

    display = name.replace("-", " ").title()
    yaml = (
        "interface:\n"
        f"  display_name: {json.dumps(display)}\n"
        f"  short_description: {json.dumps(summary, ensure_ascii=False)}\n"
    )
    if manual:
        yaml += "policy:\n  allow_implicit_invocation: false\n"
    return yaml


def heading_slug(title):
    """Use the visible link text and preserve literal underscores in code and names."""
    title = re.sub(r"\[([^\]]*)\]\([^)]+\)", r"\1", title)
    title = re.sub(
        r"`[^`]*`|(?<!\w)(_+)(\S(?:.*?\S)?)\1(?!\w)",
        lambda match: match[2] or match[0],
        title,
    )
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


class Markdown:
    """Collect links, heading IDs and fenced examples in one pass."""

    def __init__(self, path):
        self.issues = []
        self.links = []
        self.anchors = set()
        self.examples = {}
        current = None
        fence = None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "\u2014" in line:
                self.issues.append(f"line {number}: remove the em dash")
            marker = re.match(r"\s*(`{3,}|~{3,})", line)
            if marker:
                if not fence:
                    fence = marker[1]
                elif marker[1].startswith(fence) and line.strip() == marker[1]:
                    fence = None
                continue

            heading = re.match(r"^ {0,3}#{1,6}\s+(.+)", line)
            if heading:
                base = heading_slug(re.sub(r"\s+#+$", "", heading[1].strip()))
                if fence:
                    self.examples.setdefault(base, current)
                else:
                    current = self.add_heading(base)
            if not fence:
                for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", line)):
                    self.links.append((number, link))

    def add_heading(self, base):
        anchor = base
        suffix = 0
        while anchor in self.anchors:
            suffix += 1
            anchor = f"{base}-{suffix}"
        self.anchors.add(anchor)
        return anchor


def check_document(path, read_document=Markdown):
    if path.parent.name == "references" and not KEBAB.fullmatch(path.stem):
        yield "use a kebab-case reference filename"
    document = read_document(path.resolve())
    yield from document.issues
    for number, link in document.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or url.path.startswith("/"):
            continue
        target = path.parent / unquote(url.path) if url.path else path
        if not target.exists():
            yield f"line {number}: missing link target {link}"
        elif url.fragment and target.suffix == ".md":
            index = read_document(target.resolve())
            fragment = unquote(url.fragment)
            if fragment in index.anchors:
                continue
            issue = f"line {number}: missing heading {link}"
            if fragment in index.examples:
                issue += " (inside a fenced code block)"
                if index.examples[fragment]:
                    issue += f", try #{index.examples[fragment]}"
            yield issue


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", choices=["sync", "check"],
        help="sync writes agents/openai.yaml, check only reports errors",
    )
    check = parser.parse_args().command == "check"
    errors = []
    updates = {}
    roots = (COLLECTION, LOCAL)
    changes = run_path(str(MAINTENANCE / "scripts/changes.py"))
    try:
        skills, maps, directories = changes["inventory"](include_local=True)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    for path in skills.values():
        try:
            expected = render(path)
        except ValueError as error:
            errors.append(f"{path.relative_to(ROOT)}: {error}")
            continue
        target = path.parent / "agents/openai.yaml"
        if target.is_symlink() or target.parent.is_symlink():
            errors.append(f"{target.relative_to(ROOT)}: cannot sync through a symlink")
            continue
        if not target.is_file() or target.read_bytes() != expected.encode():
            updates[target] = expected
            if check:
                errors.append(f"{target.relative_to(ROOT)}: run python3 scripts/skills.py sync")

    if check:
        expected_maps = set(maps.values())
        actual_maps = set(changes["SOURCE_MAPS"].rglob("*.md"))
        for path in sorted(expected_maps - actual_maps):
            errors.append(f"{path.relative_to(ROOT)}: missing source map")
        for path in sorted(actual_maps - expected_maps):
            errors.append(f"{path.relative_to(ROOT)}: no matching published skill")
        for path in sorted(expected_maps & actual_maps):
            try:
                changes["sources"](path)
            except (OSError, ValueError) as error:
                errors.append(f"{path.relative_to(ROOT)}: {error}")

        documents = sorted(ROOT.glob("*.md"))
        for root in roots:
            documents.extend(sorted(root.rglob("*.md")))
        for directory in sorted(directories):
            if not directory.is_dir() or (directory / "SKILL.md").is_file():
                continue
            if any(not p.name.startswith(".") for p in directory.iterdir()):
                errors.append(f"{directory.relative_to(ROOT)}: missing SKILL.md")
        read_document = cache(Markdown)
        for path in documents:
            for issue in check_document(path, read_document):
                errors.append(f"{path.relative_to(ROOT)}: {issue}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if not check:
        for target, content in updates.items():
            target.parent.mkdir(exist_ok=True)
            target.write_text(content, encoding="utf-8")
            print(f"Updated {target.relative_to(ROOT)}")
    print(f"Checked {len(skills)} skills." if check else f"Updated {len(updates)} of {len(skills)} skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
