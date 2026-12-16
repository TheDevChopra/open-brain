# Governance

Open Brain is meant to be written by everyone, so most changes need no human approval.

## What merges automatically

A pull request merges itself (squash) when **all** of these are true:

1. It only touches content folders: `knowledge/`, `ideas/`, `projects/`, `prompts/`, `tools/`, `learn/`, `showcase/`, `assets/`.
2. The `content` check passes: frontmatter present, no secrets, no file over 1 MB, binaries only in `assets/`.
3. It is not a draft and changes fewer than 100 files.

GitHub asks a maintainer to approve workflow runs for first-time contributors from forks; after your first merged PR, later ones run straight away.

## What needs a maintainer

Anything under `.github/`, `scripts/`, or root files (README, licence, governance). These protect the repo for everyone.

## Moderation

Auto-merged does not mean permanent. Maintainers revert spam, plagiarism, harassment, advertising, personal data, and anything breaking the [code of conduct](CODE_OF_CONDUCT.md). Repeated abuse leads to a block.

## Becoming a maintainer

Ten merged, useful contributions plus a nomination from an existing maintainer in an issue. Maintainers review non-content changes, moderate, and keep the structure tidy.

## Licences

- Writing (Markdown, data): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit authors listed in frontmatter.
- Code (scripts, workflows, code samples): MIT.
