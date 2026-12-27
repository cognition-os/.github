#!/usr/bin/env python3
"""Check the issue forms and templates in .github/ISSUE_TEMPLATE.

GitHub drops a broken issue form from the chooser without saying why, for every
repository in the organization. This script fails (exit 1) on the mistakes that
cause that, so a pull request shows them before they reach main.

Checks:
  *.yml / *.yaml forms  valid YAML with no repeated keys; top-level name,
                        description and a non-empty body; every body element of
                        a known type; ids well-formed and unique; labels present
                        and unique; dropdown and checkbox options non-empty and
                        unique.
  config.yml            valid YAML with no repeated keys; blank_issues_enabled is
                        true or false when present.
  *.md templates        front matter present, with name and about.

Usage: check_issue_templates.py [directory]   (default .github/ISSUE_TEMPLATE)
"""
import re
import sys
from pathlib import Path

import yaml

TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes"}
ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")


class UniqueKeyLoader(yaml.SafeLoader):
    """A safe loader that refuses a key repeated in one mapping."""


def _construct_mapping(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(
                None, None, f"repeated key {key!r}", key_node.start_mark
            )
        seen.add(key)
    return loader.construct_mapping(node, deep=deep)


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def load(text):
    return yaml.load(text, Loader=UniqueKeyLoader)


def nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def check_options(where, options, errors, label_key=None):
    if not isinstance(options, list) or not options:
        errors.append(f"{where}: options must be a non-empty list")
        return
    seen = set()
    for n, option in enumerate(options, 1):
        text = option.get(label_key) if label_key and isinstance(option, dict) else option
        if label_key and not isinstance(option, dict):
            text = None
        if text is None or (isinstance(text, str) and not text.strip()):
            errors.append(f"{where}: option {n} is empty")
            continue
        text = str(text).strip()
        if text in seen:
            errors.append(f"{where}: option {text!r} appears more than once")
        seen.add(text)
        if label_key is None and text.lower() == "none":
            errors.append(f"{where}: 'None' is reserved by GitHub and cannot be an option")


def check_form(path, data, errors):
    if not isinstance(data, dict):
        errors.append(f"{path}: the form must be a YAML mapping")
        return
    for key in ("name", "description"):
        if not nonempty_str(data.get(key)):
            errors.append(f"{path}: top-level '{key}' is missing or empty")
    body = data.get("body")
    if not isinstance(body, list) or not body:
        errors.append(f"{path}: top-level 'body' must be a non-empty list")
        return
    ids, labels = set(), set()
    has_input = False
    for n, element in enumerate(body, 1):
        where = f"{path}: body item {n}"
        if not isinstance(element, dict):
            errors.append(f"{where}: must be a mapping")
            continue
        kind = element.get("type")
        if kind not in TYPES:
            errors.append(f"{where}: type {kind!r} is not one of {', '.join(sorted(TYPES))}")
            continue
        where = f"{where} ({kind})"
        attributes = element.get("attributes")
        if not isinstance(attributes, dict):
            errors.append(f"{where}: 'attributes' is missing")
            continue
        if "id" in element:
            element_id = element["id"]
            if not isinstance(element_id, str) or not ID_RE.match(element_id):
                errors.append(f"{where}: id {element_id!r} may use only letters, digits, - and _")
            elif element_id in ids:
                errors.append(f"{where}: id {element_id!r} is used more than once")
            else:
                ids.add(element_id)
        if kind == "markdown":
            if not nonempty_str(attributes.get("value")):
                errors.append(f"{where}: attributes.value is missing or empty")
            continue
        has_input = True
        label = attributes.get("label")
        if not nonempty_str(label):
            errors.append(f"{where}: attributes.label is missing or empty")
        elif label.strip() in labels:
            errors.append(f"{where}: label {label.strip()!r} is used more than once")
        else:
            labels.add(label.strip())
        if kind == "dropdown":
            check_options(where, attributes.get("options"), errors)
        elif kind == "checkboxes":
            check_options(where, attributes.get("options"), errors, label_key="label")
    if not has_input:
        errors.append(f"{path}: body needs at least one field that is not markdown")


def check_config(path, data, errors):
    if data is None:
        return
    if not isinstance(data, dict):
        errors.append(f"{path}: must be a YAML mapping")
        return
    if "blank_issues_enabled" in data and not isinstance(data["blank_issues_enabled"], bool):
        errors.append(f"{path}: blank_issues_enabled must be true or false")


def check_markdown(path, text, errors):
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        errors.append(f"{path}: front matter (between --- lines at the top) is missing")
        return
    try:
        data = load(match.group(1))
    except yaml.YAMLError as exc:
        errors.append(f"{path}: front matter is not valid YAML: {exc}")
        return
    if not isinstance(data, dict):
        errors.append(f"{path}: front matter must be a YAML mapping")
        return
    for key in ("name", "about"):
        if not nonempty_str(data.get(key)):
            errors.append(f"{path}: front matter '{key}' is missing or empty")


def main(argv):
    folder = Path(argv[1] if len(argv) > 1 else ".github/ISSUE_TEMPLATE")
    files = sorted(p for p in folder.iterdir() if p.is_file())
    if not files:
        print(f"no files in {folder}")
        return 1
    errors = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        if path.suffix in (".yml", ".yaml"):
            try:
                data = load(text)
            except yaml.YAMLError as exc:
                errors.append(f"{path}: not valid YAML: {exc}")
                continue
            if path.stem == "config":
                check_config(path, data, errors)
            else:
                check_form(path, data, errors)
        elif path.suffix == ".md":
            check_markdown(path, text, errors)
    for error in errors:
        file, _, message = error.partition(": ")
        print(f"::error file={file}::" + message.replace("\n", "%0A"))
    print(f"checked {len(files)} files, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
