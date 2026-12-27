# cognition.os — GitHub defaults

The default issue templates, pull request template and contributing guide for every [cognition-os](https://github.com/cognition-os) repository without its own.

## Overview

The special `.github` repository of the [cognition-os](https://github.com/cognition-os) organization. GitHub reads it in one way:

- Files under `.github/`, and `CONTRIBUTING.md`, are the **defaults** for every repository in the organization that has no files of its own: issue templates, the pull request template and the contributing guide.

The organization has no profile yet (`profile/README.md`), so its GitHub page shows only its repositories.

## Features

- Default issue templates, each setting an organization issue type (Initiative > Epic > Feature / Task / Bug):
  - **Bug** (type Bug), **Work item** and **Decision needed** (type Task): Markdown templates.
  - **Feature request** (type Feature), **Epic** and **Initiative**: issue forms (YAML).
- Issue chooser (`config.yml`): blank issues are allowed; no contact links.
- Default pull request template (`.github/pull_request_template.md`).
- Default contributing guide (`CONTRIBUTING.md`): which issue template to use, how to open a pull request, and how to write both in plain English.

## Tech stack

Markdown, Markdown issue templates and GitHub issue-form YAML. No build or runtime.

## Repository structure

```
.github/ISSUE_TEMPLATE/bug.md               Bug template (type Bug)
.github/ISSUE_TEMPLATE/config.yml           issue chooser: blank issues allowed
.github/ISSUE_TEMPLATE/decision-needed.md   Decision needed template (type Task)
.github/ISSUE_TEMPLATE/epic.yml             Epic form (type Epic)
.github/ISSUE_TEMPLATE/feature.yml          Feature request form (type Feature)
.github/ISSUE_TEMPLATE/initiative.yml       Initiative form (type Initiative)
.github/ISSUE_TEMPLATE/work-item.md         Work item template (type Task)
.github/pull_request_template.md            default pull request template
CONTRIBUTING.md                             default contributing guide
README.md                                   this file
```

## Getting started

Prerequisites: write access to `cognition-os/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone cognition-os/.github
cd .github
# edit a file under .github/ or CONTRIBUTING.md, then open a pull request
```

There is nothing to install or build. No environment variables or secrets.

## Deployment

Changes take effect as soon as they reach `main`: the defaults apply to every repository without its own. This repository must stay **public** for GitHub to use it. A repository with its own `.github/ISSUE_TEMPLATE/` folder, pull request template or contributing guide uses those instead.

## Related repositories

- [All cognition-os repositories](https://github.com/orgs/cognition-os/repositories).

## Security

This organization has no security policy of its own yet. Please do not report a vulnerability in a public issue; report it privately to security@moraph.com, as published in [www.moraph.com/.well-known/security.txt](https://www.moraph.com/.well-known/security.txt).

## License / ownership

Proprietary. All rights reserved.
