# cognition.os — GitHub defaults

The public profile of the [cognition-os](https://github.com/cognition-os) organization, and the default issue templates, pull request template, security policy and contributing guide for every cognition-os repository without its own.

## Overview

The special `.github` repository of the [cognition-os](https://github.com/cognition-os) organization. GitHub reads it in two ways:

- `profile/README.md` is the organization's **public profile**, shown on [github.com/cognition-os](https://github.com/cognition-os).
- Files under `.github/`, and `CONTRIBUTING.md`, are the **defaults** for every repository in the organization that has no files of its own: issue templates, the pull request template, the security policy and the contributing guide.

Every statement in the profile has a source, linked in the profile itself: the security contact and policy come from [www.moraph.com/.well-known/security.txt](https://www.moraph.com/.well-known/security.txt). No public page describes cognition.os yet, so the profile does not describe it; add a description only with a public source for it.

## Features

- Organization profile (`profile/README.md`): where the repositories are, how to report a vulnerability, and where the default templates live.
- Default issue templates, each setting an organization issue type (Initiative > Epic > Feature / Task / Bug):
  - **Bug** (type Bug), **Work item** and **Decision needed** (type Task): Markdown templates.
  - **Feature request** (type Feature), **Epic** and **Initiative**: issue forms (YAML).
- Issue chooser (`config.yml`): blank issues are allowed; one contact link, "Report a security weakness privately", goes to [trust.moraph.com/vulnerability-reporting](https://trust.moraph.com/vulnerability-reporting).
- Default pull request template (`.github/pull_request_template.md`).
- An automatic check on every pull request (`.github/workflows/check-issue-templates.yml`): it fails if an issue form or template is broken in a way that would make GitHub drop it from the chooser. The forms and `config.yml` are checked with [check-jsonschema](https://github.com/python-jsonschema/check-jsonschema) against the public [SchemaStore](https://www.schemastore.org) schemas, which follow GitHub's documentation (raise the pinned version to take newer ones); a small script then checks what those schemas do not, such as a repeated id or label, a dropdown option called "None", a Markdown template without `name` and `about`, or a template whose `type` is missing or is not one of the organization's issue types (the fixed list at the top of the script: Task, Bug, Feature, Initiative, Epic; refresh it with `gh api orgs/cognition-os/issue-types` when a type is added or renamed).
- Default security policy (`.github/SECURITY.md`): how to report a vulnerability privately and what to include. GitHub shows it on the Security tab of every repository without its own.
- Default contributing guide (`CONTRIBUTING.md`): which issue template to use, how to open a pull request, and how to write both in plain English.
- Some of these files are written centrally and overwritten by a sync; see [Centrally synced files](#centrally-synced-files).

## Tech stack

Markdown, Markdown issue templates and GitHub issue-form YAML. No build or runtime.

## Repository structure

```
.github/ISSUE_TEMPLATE/bug.md               Bug template (type Bug)                     synced: edit in moraph-com/factory
.github/ISSUE_TEMPLATE/config.yml           issue chooser: blank issues allowed, private security reporting link   local
.github/ISSUE_TEMPLATE/decision-needed.md   Decision needed template (type Task)        synced: edit in moraph-com/factory
.github/ISSUE_TEMPLATE/epic.yml             Epic form (type Epic)                       local
.github/ISSUE_TEMPLATE/feature.yml          Feature request form (type Feature)         local
.github/ISSUE_TEMPLATE/initiative.yml       Initiative form (type Initiative)           local, except the Target quarter list (synced)
.github/ISSUE_TEMPLATE/work-item.md         Work item template (type Task)              synced: edit in moraph-com/factory
.github/SECURITY.md                         default security policy                     local
.github/pull_request_template.md            default pull request template               synced: edit in moraph-com/factory
.github/scripts/check_issue_templates.py    checks the rules those schemas leave out      local
.github/workflows/check-issue-templates.yml checks the forms against public schemas of GitHub's rules, then runs that script, on every pull request, push to main and weekly   local
CONTRIBUTING.md                             default contributing guide                  local
profile/README.md                           organization profile, shown on github.com/cognition-os   local
README.md                                   this file                                   local
```

### Centrally synced files

The central template sync in [moraph-com/factory](https://github.com/moraph-com/factory) (`scripts/org-templates.mjs`) writes these files and opens a pull request here whenever they differ from its copies. An edit made only in this repository is undone at the next sync:

- `.github/ISSUE_TEMPLATE/bug.md`
- `.github/ISSUE_TEMPLATE/work-item.md`
- `.github/ISSUE_TEMPLATE/decision-needed.md`
- `.github/pull_request_template.md`
- the **Target quarter** options in `.github/ISSUE_TEMPLATE/initiative.yml`: rewritten daily by the same script (`--quarters`, run from `machine/reporter/ms-report.sh`) so the list starts at the current quarter. The template check fails when the list starts before the current quarter (UTC), and runs weekly as well as on pull requests, so a stopped sync shows up as a failed check.

To change any of them, change them in moraph-com/factory: `scripts/org-templates.mjs` and its `.github` copies of these templates. The sync then carries the change here.

These files are local and safe to edit here: `feature.yml`, `epic.yml`, `initiative.yml` (everything except its Target quarter options), `config.yml`, `SECURITY.md`, the template check and its workflow, `CONTRIBUTING.md`, `profile/README.md` and `README.md`.

## Getting started

Prerequisites: write access to `cognition-os/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone cognition-os/.github
cd .github
# edit profile/README.md, CONTRIBUTING.md or a local file under .github/, then open a pull request
```

Before you edit, check [Centrally synced files](#centrally-synced-files): `bug.md`, `work-item.md`, `decision-needed.md`, `pull_request_template.md` and the Initiative form's Target quarter list are changed in moraph-com/factory, not here.

There is nothing to install or build. No environment variables or secrets. To run the template check locally (Python 3), in this order:

```sh
pip install -r .github/scripts/requirements.txt
check-jsonschema --builtin-schema vendor.github-issue-forms .github/ISSUE_TEMPLATE/{epic,feature,initiative}.yml
check-jsonschema --builtin-schema vendor.github-issue-config .github/ISSUE_TEMPLATE/config.yml
python3 .github/scripts/check_issue_templates.py
```

If you change `.github/scripts/check_issue_templates.py`, run its tests too (they need `ruamel.yaml`, which check-jsonschema installs). Each rule has a broken example that must fail it, so a rule that stops working fails CI:

```sh
python3 -m unittest discover -s .github/scripts -p 'test_*.py'
```

## Deployment

Changes take effect as soon as they reach `main`: the profile shows on the organization's page and the defaults apply to every repository without its own. This repository must stay **public** for GitHub to use it. A repository with its own `.github/ISSUE_TEMPLATE/` folder, pull request template, `SECURITY.md` or contributing guide uses those instead.

The synced files reach `main` through sync pull requests from moraph-com/factory (most of this repository's history so far is such pull requests). Merging a local edit to one of them does not last: the next sync puts back the central copy.

## Related repositories

- [All cognition-os repositories](https://github.com/orgs/cognition-os/repositories).

## Security

See [`.github/SECURITY.md`](.github/SECURITY.md), the security policy for this and every cognition-os repository without its own. Please do not report a vulnerability in a public issue; report it privately to security@moraph.com or through [trust.moraph.com/vulnerability-reporting](https://trust.moraph.com/vulnerability-reporting).

## License / ownership

Proprietary. All rights reserved.

<!-- factory:current-work -->

## Current work

What Moraph Factory's agents are working on in this repository, refreshed automatically (2026-12-27). Each issue holds the detail.

Nothing is in progress right now.

<!-- /factory:current-work -->
