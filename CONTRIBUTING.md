# Contributing to cognition.os

How to report a problem, ask for something or propose a change in any [cognition-os](https://github.com/cognition-os) repository that has no contributing guide of its own. If a repository's README adds steps, such as setup or tests, follow those too.

## Security problems and private information

Never report a security weakness in an issue or a pull request. Email security@moraph.com instead; [how reporting works](https://trust.moraph.com/vulnerability-reporting).

Never paste passwords, keys, tokens or anyone's personal details into an issue, a pull request or a commit.

## File an issue

Search the repository's existing issues first. If yours is new, open the **Issues** tab, choose **New issue** and pick the template that fits:

| Template | Use it when |
|----------|-------------|
| **Bug** | Something is broken. |
| **Feature request** | You want something new, or an improvement to something that exists. |
| **Work item** | There is one piece of work to do, with a clear finish line. |
| **Decision needed** | A person must choose between options before work can go on. |
| **Epic** | A body of work is large enough to split into features, work items and bugs. |
| **Initiative** | An outcome will take a quarter or more and is made up of epics. |

If none fits, open a blank issue. Replace every example in the template with your own words. If you do not know something, say so rather than guess.

## Open a pull request

1. Make the change on a new branch (or in a fork, if you cannot push to the repository), never directly on `main`.
2. Keep it to one purpose. File an issue for anything else you notice.
3. Run the checks the repository's README describes, if it has any.
4. Open the pull request against `main` and fill in every section of the template that appears. Link the issue it finishes with `Closes #` and the issue's number.
5. Say what you checked and what you could not check. Give the real results, failures included.

## Write titles and descriptions in plain English

Titles and descriptions of issues and pull requests follow **Moraph's writing standard for work records**. That document is internal; these are the points to follow, and the templates are laid out to match:

- **The title says the outcome or the problem** in plain words, in under about 80 characters: "Charge each order only once, even if Pay is clicked repeatedly", not a code name. Where a form starts the title for you (such as `[Epic]:`), keep that and write the rest after it.
- **The summary comes first**, written for a reader who has not seen the code or the conversation: what this is, why it matters and what will be different.
- **Technical details go last**, under their own heading, so other readers can stop before them.
- **Define any technical term** the first time you use it.
- **Use numbers and dates** where you have them: "23 customers in the last 30 days", not "many customers recently".
