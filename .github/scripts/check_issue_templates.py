#!/usr/bin/env python3
"""Check the rules for issue forms and templates that the public schemas do not hold.

GitHub drops a broken issue form from the chooser without saying why, for every
repository in the organization. The workflow check-issue-templates.yml first
validates every form and config.yml with check-jsonschema, against SchemaStore's
schemas of GitHub's rules. This script runs after that, on forms that passed, and
fails (exit 1) on what the schemas let through. Do not repeat a schema rule here.

Checks:
  *.yml / *.yaml forms  no text that is only spaces in name, description, a
                        label, an option or a markdown value; ids and labels
                        unique; dropdown and checkbox options unique; no
                        dropdown option "None" (GitHub reserves it); at least
                        one field that is not markdown; in a dropdown with
                        id quarter, the first "YYYY Qn" option is not before
                        today's quarter (UTC), so a stopped quarter sync fails.
  *.md templates        front matter present, valid YAML with no repeated keys,
                        with name and about. (There is no schema for these.)
  both                  a type that is one of the organization's issue types
                        (ISSUE_TYPES below). The schemas accept any text, and
                        an issue opened from a template with an unknown type
                        gets no type at all.

Needs ruamel.yaml, which check-jsonschema installs.

Usage: check_issue_templates.py [directory]   (default .github/ISSUE_TEMPLATE)
Set CHECK_TODAY=YYYY-MM-DD to check the quarter list as of another day.
"""
import os
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.error import YAMLError

# The organization's issue types. Refresh when a type is added or renamed:
#   gh api orgs/cognition-os/issue-types --jq '.[].name'
ISSUE_TYPES = ("Task", "Bug", "Feature", "Initiative", "Epic")


def load(text):
    """Read YAML; a key repeated in one mapping is an error."""
    return YAML(typ="safe").load(text)


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def check_options(where, options, errors):
    seen = set()
    for n, option in enumerate(options, 1):
        text = option.strip()
        if not text:
            errors.append(f"{where}: option {n} is empty")
        elif text in seen:
            errors.append(f"{where}: option {text!r} appears more than once")
        seen.add(text)


QUARTER = re.compile(r"^(\d{4}) Q([1-4])$")


def today():
    value = os.environ.get("CHECK_TODAY")
    if value:
        return date.fromisoformat(value)
    return datetime.now(timezone.utc).date()


def check_quarters(where, options, errors):
    """The first "YYYY Qn" option must not be before today's quarter (UTC)."""
    for option in options:
        match = QUARTER.match(option.strip())
        if match:
            break
    else:
        errors.append(f"{where}: no option of the form 'YYYY Qn'")
        return
    now = today()
    current = (now.year, (now.month - 1) // 3 + 1)
    first = (int(match.group(1)), int(match.group(2)))
    if first < current:
        errors.append(
            f"{where}: the quarter list starts at {option.strip()!r}, before the current "
            f"quarter {current[0]} Q{current[1]}; the daily quarter sync from "
            "moraph-com/factory (scripts/org-templates.mjs --quarters) has stopped"
        )


def check_type(path, where, data, errors):
    value = data.get("type")
    if not nonempty_str(value):
        errors.append(f"{path}: {where}'type' is missing; set one of {', '.join(ISSUE_TYPES)}")
    elif value.strip() not in ISSUE_TYPES:
        errors.append(
            f"{path}: {where}type {value!r} is not an issue type of the organization;"
            f" use one of {', '.join(ISSUE_TYPES)}"
        )


def check_form(path, data, errors):
    check_type(path, "top-level ", data, errors)
    for key in ("name", "description"):
        if not nonempty_str(data[key]):
            errors.append(f"{path}: top-level '{key}' is empty")
    ids, labels = set(), set()
    has_input = False
    for n, element in enumerate(data["body"], 1):
        kind = element["type"]
        where = f"{path}: body item {n} ({kind})"
        attributes = element["attributes"]
        if "id" in element:
            if element["id"] in ids:
                errors.append(f"{where}: id {element['id']!r} is used more than once")
            ids.add(element["id"])
        if kind == "markdown":
            if not nonempty_str(attributes["value"]):
                errors.append(f"{where}: attributes.value is empty")
            continue
        has_input = True
        label = attributes["label"].strip()
        if not label:
            errors.append(f"{where}: attributes.label is empty")
        elif label in labels:
            errors.append(f"{where}: label {label!r} is used more than once")
        labels.add(label)
        if kind == "dropdown":
            check_options(where, attributes["options"], errors)
            if any(option.strip().lower() == "none" for option in attributes["options"]):
                errors.append(f"{where}: 'None' is reserved by GitHub and cannot be an option")
            if element.get("id") == "quarter":
                check_quarters(where, attributes["options"], errors)
        elif kind == "checkboxes":
            check_options(where, [option["label"] for option in attributes["options"]], errors)
    if not has_input:
        errors.append(f"{path}: body needs at least one field that is not markdown")


def check_markdown(path, text, errors):
    text = text.removeprefix("\ufeff")
    match = re.match(r"^---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", text, re.S)
    if not match:
        errors.append(f"{path}: front matter (between --- lines at the top) is missing")
        return
    try:
        data = load(match.group(1))
    except YAMLError as exc:
        errors.append(f"{path}: front matter is not valid YAML: {exc}")
        return
    if not isinstance(data, dict):
        errors.append(f"{path}: front matter must be a YAML mapping")
        return
    for key in ("name", "about"):
        if not nonempty_str(data.get(key)):
            errors.append(f"{path}: front matter '{key}' is missing or empty")
    check_type(path, "front matter ", data, errors)


def main(argv):
    folder = Path(argv[1] if len(argv) > 1 else ".github/ISSUE_TEMPLATE")
    files = sorted(p for p in folder.iterdir() if p.is_file())
    if not files:
        print(f"no files in {folder}")
        return 1
    errors = []
    checked = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        if path.suffix in (".yml", ".yaml") and path.stem != "config":
            check_form(path, load(text), errors)
        elif path.suffix == ".md":
            check_markdown(path, text, errors)
        else:
            continue
        checked += 1
    for error in errors:
        file, _, message = error.partition(": ")
        print(f"::error file={file}::" + message.replace("\n", "%0A"))
    print(f"checked {checked} files, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
