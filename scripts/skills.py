"""Generate and check skill metadata using the Python standard library."""

import argparse
import json
import re
import sys
from pathlib import Path
from runpy import run_path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
COLLECTION = ROOT / "skills"
LOCAL = ROOT / ".agents/skills"
MAINTENANCE = LOCAL / "maintain-skills"
SOURCE_MAPS = MAINTENANCE / "references"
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


def check_document(path):
    if path.parent.name == "references" and not KEBAB.fullmatch(path.stem):
        yield "use a kebab-case reference filename"
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if "\u2014" in line:
            yield f"line {number}: remove the em dash"
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if marker and not fence:
            fence = marker[1]
            continue
        if fence:
            if line.strip() == fence:
                fence = None
            continue
        for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", line)):
            url = urlsplit(link)
            if url.scheme or url.netloc or url.path.startswith("/"):
                continue
            target = path.parent / unquote(url.path) if url.path else path
            if not target.exists():
                yield f"line {number}: missing link target {link}"
            elif url.fragment and target.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                if unquote(url.fragment) not in anchors:
                    yield f"line {number}: missing heading {link}"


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
    skills = [path for root in roots for path in sorted(root.rglob("SKILL.md"))]
    published = list(COLLECTION.glob("*/*/SKILL.md"))
    if not published:
        parser.error("no skills found under skills/<category>/<skill>/")

    directories = set(COLLECTION.glob("*/*")) | set(LOCAL.glob("*"))
    names = set()
    for path in skills:
        if path.parent not in directories:
            errors.append(
                f"{path.relative_to(ROOT)}: expected skills/<category>/<skill>/SKILL.md "
                "or .agents/skills/<skill>/SKILL.md"
            )
            continue
        if path.parent.name in names:
            errors.append(f"{path.relative_to(ROOT)}: duplicate skill name {path.parent.name}")
        names.add(path.parent.name)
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
        expected_maps = {
            SOURCE_MAPS / p.parent.relative_to(COLLECTION).with_suffix(".md")
            for p in published
        }
        actual_maps = set(SOURCE_MAPS.rglob("*.md"))
        for path in sorted(expected_maps - actual_maps):
            errors.append(f"{path.relative_to(ROOT)}: missing source map")
        for path in sorted(actual_maps - expected_maps):
            errors.append(f"{path.relative_to(ROOT)}: no matching published skill")
        read_sources = run_path(str(MAINTENANCE / "scripts/changes.py"))["sources"]
        for path in sorted(expected_maps & actual_maps):
            try:
                read_sources(path)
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
        for path in documents:
            errors.extend(f"{path.relative_to(ROOT)}: {issue}" for issue in check_document(path))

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
