# cognition.os — GitHub defaults

The default issue templates, pull request template and security policy for every [cognition-os](https://github.com/cognition-os) repository without its own.

## Overview

The special `.github` repository of the [cognition-os](https://github.com/cognition-os) organization. GitHub reads it in one way:

- Files under `.github/` are the **defaults** for every repository in the organization that has no files of its own: issue templates, the pull request template and the security policy.

The organization has no profile yet (`profile/README.md`), so its GitHub page shows only its repositories.

## Features

- Default issue templates, each setting an organization issue type (Initiative > Epic > Feature / Task / Bug):
  - **Bug** (type Bug), **Work item** and **Decision needed** (type Task): Markdown templates.
  - **Feature request** (type Feature), **Epic** and **Initiative**: issue forms (YAML).
- Issue chooser (`config.yml`): blank issues are allowed; no contact links.
- Default pull request template (`.github/pull_request_template.md`).
- Default security policy (`.github/SECURITY.md`): how to report a vulnerability privately and what to include. GitHub shows it on the Security tab of every repository without its own.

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
.github/SECURITY.md                         default security policy
.github/pull_request_template.md            default pull request template
README.md                                   this file
```

## Getting started

Prerequisites: write access to `cognition-os/.github` and the GitHub CLI (`gh`) or a browser.

```sh
gh repo clone cognition-os/.github
cd .github
# edit a file under .github/, then open a pull request
```

There is nothing to install or build. No environment variables or secrets.

## Deployment

Changes take effect as soon as they reach `main`: the default templates and security policy apply to every repository without its own. This repository must stay **public** for GitHub to use it. A repository with its own `.github/ISSUE_TEMPLATE/` folder, pull request template or `SECURITY.md` uses those instead.

## Related repositories

- [All cognition-os repositories](https://github.com/orgs/cognition-os/repositories).

## Security

See [`.github/SECURITY.md`](.github/SECURITY.md), the security policy for this and every cognition-os repository without its own. Please do not report a vulnerability in a public issue; report it privately to security@moraph.com or through [trust.moraph.com/vulnerability-reporting](https://trust.moraph.com/vulnerability-reporting).

## License / ownership

Proprietary. All rights reserved.
