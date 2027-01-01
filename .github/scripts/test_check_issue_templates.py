#!/usr/bin/env python3
"""Tests for check_issue_templates.py: one broken example for each rule it checks.

Each test breaks one rule and asserts the script reports that rule, so deleting or
breaking a rule in the script fails CI. The real templates only show that valid
forms pass.

Needs ruamel.yaml, which check-jsonschema installs.

Usage: python3 -m unittest discover -s .github/scripts -p 'test_*.py'
   or: python3 .github/scripts/test_check_issue_templates.py
(Not "python3 -m unittest .github/scripts/...": a path that starts with a dot
is not an importable module name.)
"""
import contextlib
import io
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_issue_templates as cit  # noqa: E402

REPO = Path(__file__).resolve().parents[2]

VALID_FORM = """\
name: Example
description: An example form.
type: Feature
body:
  - type: markdown
    attributes:
      value: Read this first.
  - type: input
    id: title
    attributes:
      label: Title
  - type: dropdown
    id: size
    attributes:
      label: Size
      options: [Small, Large]
  - type: checkboxes
    id: checks
    attributes:
      label: Checks
      options:
        - label: I searched first
        - label: I read the guide
"""

VALID_MARKDOWN = """\
---
name: Bug
about: Something is broken.
type: Bug
---
Body text.
"""


def form():
    """A fresh copy of VALID_FORM, for one test to break."""
    return cit.load(VALID_FORM)


def form_errors(data):
    errors = []
    cit.check_form("form.yml", data, errors)
    return errors


def markdown_errors(text):
    errors = []
    cit.check_markdown("template.md", text, errors)
    return errors


class FormRules(unittest.TestCase):
    def assertOnly(self, errors, fragment):
        """Exactly one problem is reported, and it names the broken rule."""
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(fragment, errors[0])

    def body(self, data, n):
        return data["body"][n - 1]

    def test_valid_form_has_no_problems(self):
        self.assertEqual(form_errors(form()), [])

    def test_empty_name(self):
        data = form()
        data["name"] = "   "
        self.assertOnly(form_errors(data), "top-level 'name' is empty")

    def test_empty_description(self):
        data = form()
        data["description"] = " "
        self.assertOnly(form_errors(data), "top-level 'description' is empty")

    def test_empty_markdown_value(self):
        data = form()
        self.body(data, 1)["attributes"]["value"] = "  \n"
        self.assertOnly(form_errors(data), "attributes.value is empty")

    def test_empty_label(self):
        data = form()
        self.body(data, 2)["attributes"]["label"] = "  "
        self.assertOnly(form_errors(data), "attributes.label is empty")

    def test_repeated_id(self):
        data = form()
        self.body(data, 3)["id"] = "title"
        self.assertOnly(form_errors(data), "id 'title' is used more than once")

    def test_repeated_label(self):
        data = form()
        self.body(data, 3)["attributes"]["label"] = "Title "
        self.assertOnly(form_errors(data), "label 'Title' is used more than once")

    def test_empty_dropdown_option(self):
        data = form()
        self.body(data, 3)["attributes"]["options"] = ["Small", " "]
        self.assertOnly(form_errors(data), "option 2 is empty")

    def test_repeated_dropdown_option(self):
        data = form()
        self.body(data, 3)["attributes"]["options"] = ["Small", "Small "]
        self.assertOnly(form_errors(data), "option 'Small' appears more than once")

    def test_dropdown_option_none_is_reserved(self):
        data = form()
        self.body(data, 3)["attributes"]["options"] = ["Small", " none "]
        self.assertOnly(form_errors(data), "'None' is reserved by GitHub")

    def test_empty_checkbox_option(self):
        data = form()
        self.body(data, 4)["attributes"]["options"][1]["label"] = "  "
        self.assertOnly(form_errors(data), "option 2 is empty")

    def test_repeated_checkbox_option(self):
        data = form()
        self.body(data, 4)["attributes"]["options"][1]["label"] = "I searched first"
        self.assertOnly(form_errors(data), "option 'I searched first' appears more than once")

    def test_body_only_markdown(self):
        data = form()
        data["body"] = data["body"][:1]
        self.assertOnly(form_errors(data), "at least one field that is not markdown")

    def test_repeated_key_is_an_error(self):
        with self.assertRaises(cit.YAMLError):
            cit.load("name: A\nname: B\n")


class MarkdownRules(unittest.TestCase):
    def assertOnly(self, errors, fragment):
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(fragment, errors[0])

    def test_valid_template_has_no_problems(self):
        self.assertEqual(markdown_errors(VALID_MARKDOWN), [])

    def test_front_matter_missing(self):
        self.assertOnly(markdown_errors("name: Bug\nabout: x\n\nBody.\n"), "front matter")

    def test_front_matter_not_valid_yaml(self):
        text = "---\nname: [Bug\nabout: x\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "front matter is not valid YAML")

    def test_front_matter_repeated_key(self):
        text = "---\nname: Bug\nname: Other\nabout: x\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "front matter is not valid YAML")

    def test_front_matter_not_a_mapping(self):
        text = "---\n- name\n- about\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "front matter must be a YAML mapping")

    def test_name_missing(self):
        text = "---\nabout: Something is broken.\ntype: Bug\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "front matter 'name' is missing or empty")

    def test_about_empty(self):
        text = "---\nname: Bug\nabout: '  '\ntype: Bug\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "front matter 'about' is missing or empty")

    def test_type_missing(self):
        text = "---\nname: Bug\nabout: Something is broken.\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "'type' is missing")

    def test_type_unknown(self):
        text = "---\nname: Bug\nabout: Something is broken.\ntype: Fetaure\n---\nBody.\n"
        self.assertOnly(markdown_errors(text), "is not an issue type of the organization")


class Main(unittest.TestCase):
    """main() over a folder: exit code and which files it reads."""

    def run_main(self, files):
        with tempfile.TemporaryDirectory() as folder:
            for name, text in files.items():
                Path(folder, name).write_text(textwrap.dedent(text), encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cit.main(["check", folder])
        return code, out.getvalue()

    def test_all_valid_folder_passes(self):
        code, out = self.run_main({
            "form.yml": VALID_FORM,
            "bug.md": VALID_MARKDOWN,
            "config.yml": "blank_issues_enabled: false\n",
            "notes.txt": "ignored\n",
        })
        self.assertEqual(code, 0, out)
        self.assertIn("checked 2 files, 0 problems", out)

    def test_broken_template_fails_with_annotation(self):
        code, out = self.run_main({"form.yaml": VALID_FORM, "bug.md": "No front matter.\n"})
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"::error file=\S+bug\.md::front matter .* is missing")
        self.assertIn("checked 2 files, 1 problems", out)

    def test_empty_folder_fails(self):
        code, out = self.run_main({})
        self.assertEqual(code, 1, out)

    def test_current_templates_pass(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cit.main(["check", str(REPO / ".github" / "ISSUE_TEMPLATE")])
        self.assertEqual(code, 0, out.getvalue())


if __name__ == "__main__":
    unittest.main()
