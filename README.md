# cognition.os — GitHub defaults

The default issue templates and pull request template for every [cognition-os](https://github.com/cognition-os) repository without its own.

## Overview

The special `.github` repository of the [cognition-os](https://github.com/cognition-os) organization. GitHub reads it in one way:

- Files under `.github/` are the **defaults** for every repository in the organization that has no files of its own: issue templates and the pull request template.

The organization has no profile yet (`profile/README.md`), so its GitHub page shows only its repositories.

## Features

- Default issue templates, each setting an organization issue type (Initiative > Epic > Feature / Task / Bug):
  - **Bug** (type Bug), **Work item** and **Decision needed** (type Task): Markdown templates.
  - **Feature request** (type Feature), **Epic** and **Initiative**: issue forms (YAML).
- Issue chooser (`config.yml`): blank issues are allowed; one contact link, "Report a security weakness privately", goes to [trust.moraph.com/vulnerability-reporting](https://trust.moraph.com/vulnerability-reporting).
- Default pull request template (`.github/pull_request_template.md`).
- An automatic check on every pull request (`.github/workflows/check-issue-templates.yml`): it fails if an issue form or template is broken in a way that would make GitHub drop it from the chooser, such as a repeated dropdown option, a repeated id or key, an unknown field type, or a Markdown template without `name` and `about`.

## Tech stack

Markdown, Markdown issue templates and GitHub issue-form YAML. No build or runtime.

## Repository structure

```
.github/ISSUE_TEMPLATE/bug.md               Bug template (type Bug)
.github/ISSUE_TEMPLATE/config.yml           issue chooser: blank issues allowed, private security reporting link
.github/ISSUE_TEMPLATE/decision-needed.md   Decision needed template (type Task)
.github/ISSUE_TEMPLATE/epic.yml             Epic form (type Epic)
.github/ISSUE_TEMPLATE/feature.yml          Feature request form (type Feature)
.github/ISSUE_TEMPLATE/initiative.yml       Initiative form (type Initiative)
.github/ISSUE_TEMPLATE/work-item.md         Work item template (type Task)
.github/pull_request_template.md            default pull request template
.github/scripts/check_issue_templates.py    checks the issue forms and templates
.github/workflows/check-issue-templates.yml runs that check on every pull request and push to main
README.md                                   this file
```

## Getting started

Prerequisites: write access to `cognition-os/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone cognition-os/.github
cd .github
# edit a file under .github/, then open a pull request
```

There is nothing to install or build. No environment variables or secrets. To run the template check locally (Python 3 with PyYAML): `python3 .github/scripts/check_issue_templates.py`.

## Deployment

Changes take effect as soon as they reach `main`: the default templates apply to every repository without its own. This repository must stay **public** for GitHub to use it. A repository with its own `.github/ISSUE_TEMPLATE/` folder or pull request template uses those instead.

## Related repositories

- [All cognition-os repositories](https://github.com/orgs/cognition-os/repositories).

## Security

This organization has no security policy of its own yet. Please do not report a vulnerability in a public issue; report it privately to security@moraph.com, as published in [www.moraph.com/.well-known/security.txt](https://www.moraph.com/.well-known/security.txt).

## License / ownership

Proprietary. All rights reserved.

<!-- factory:current-work -->

## Current work

What Moraph Factory's agents are working on in this repository, refreshed automatically (2026-12-27). Each issue holds the detail.

**In progress**

- [Merge train: land the ready pull requests into main of cognition-os/.github](https://github.com/cognition-os/.github/issues/20) (in progress)

<!-- /factory:current-work -->
