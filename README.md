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
- Issue chooser (`config.yml`): blank issues are allowed; no contact links.
- Default pull request template (`.github/pull_request_template.md`).
- Some of these files are written centrally and overwritten by a sync; see [Centrally synced files](#centrally-synced-files).

## Tech stack

Markdown, Markdown issue templates and GitHub issue-form YAML. No build or runtime.

## Repository structure

```
.github/ISSUE_TEMPLATE/bug.md               Bug template (type Bug)                     synced: edit in moraph-com/factory
.github/ISSUE_TEMPLATE/config.yml           issue chooser: blank issues allowed         local
.github/ISSUE_TEMPLATE/decision-needed.md   Decision needed template (type Task)        synced: edit in moraph-com/factory
.github/ISSUE_TEMPLATE/epic.yml             Epic form (type Epic)                       local
.github/ISSUE_TEMPLATE/feature.yml          Feature request form (type Feature)         local
.github/ISSUE_TEMPLATE/initiative.yml       Initiative form (type Initiative)           local, except the Target quarter list (synced)
.github/ISSUE_TEMPLATE/work-item.md         Work item template (type Task)              synced: edit in moraph-com/factory
.github/pull_request_template.md            default pull request template               synced: edit in moraph-com/factory
README.md                                   this file                                   local
```

### Centrally synced files

The central template sync in [moraph-com/factory](https://github.com/moraph-com/factory) (`scripts/org-templates.mjs`) writes these files and opens a pull request here whenever they differ from its copies. An edit made only in this repository is undone at the next sync:

- `.github/ISSUE_TEMPLATE/bug.md`
- `.github/ISSUE_TEMPLATE/work-item.md`
- `.github/ISSUE_TEMPLATE/decision-needed.md`
- `.github/pull_request_template.md`
- the **Target quarter** options in `.github/ISSUE_TEMPLATE/initiative.yml`: rewritten daily by the same script (`--quarters`, run from `machine/reporter/ms-report.sh`) so the list starts at the current quarter.

To change any of them, change them in moraph-com/factory: `scripts/org-templates.mjs` and its `.github` copies of these templates. The sync then carries the change here.

These files are local and safe to edit here: `feature.yml`, `epic.yml`, `initiative.yml` (everything except its Target quarter options), `config.yml` and `README.md`.

## Getting started

Prerequisites: write access to `cognition-os/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone cognition-os/.github
cd .github
# edit a local file under .github/, then open a pull request
```

Before you edit, check [Centrally synced files](#centrally-synced-files): `bug.md`, `work-item.md`, `decision-needed.md`, `pull_request_template.md` and the Initiative form's Target quarter list are changed in moraph-com/factory, not here.

There is nothing to install or build. No environment variables or secrets.

## Deployment

Changes take effect as soon as they reach `main`: the default templates apply to every repository without its own. This repository must stay **public** for GitHub to use it. A repository with its own `.github/ISSUE_TEMPLATE/` folder or pull request template uses those instead.

The synced files reach `main` through sync pull requests from moraph-com/factory (most of this repository's history so far is such pull requests). Merging a local edit to one of them does not last: the next sync puts back the central copy.

## Related repositories

- [All cognition-os repositories](https://github.com/orgs/cognition-os/repositories).

## Security

This organization has no security policy of its own yet. Please do not report a vulnerability in a public issue; report it privately to security@moraph.com, as published in [www.moraph.com/.well-known/security.txt](https://www.moraph.com/.well-known/security.txt).

## License / ownership

Proprietary. All rights reserved.
