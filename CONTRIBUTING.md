# Contribution guidelines

## Reporting issues

Report bugs and feature requests through the
[issue tracker](https://github.com/cledouarec/jira2confluence-gantt/issues).
Before opening a new issue, check that it has not already been reported.

Report security vulnerabilities privately, as described in
[SECURITY.md](SECURITY.md), never in a public issue.

## Pull requests

- Create a dedicated branch from `main`.
- Keep changes focused: one topic per pull request.
- Make sure `uv run pytest` and `uv run pre-commit run --all-files` pass
  before submitting.

## Commit Message Format

This project follows the
[Conventional Commits](https://www.conventionalcommits.org/) specification,
enforced by [Commitizen](https://commitizen-tools.github.io/commitizen/).

### Commit Message Header

```text
<type>(<scope>): <short summary>
```

#### Type

| Type       | Description                                        |
| ---------- | -------------------------------------------------- |
| `feat`     | A new feature                                      |
| `fix`      | A bug fix                                          |
| `docs`     | Documentation only changes                         |
| `style`    | Formatting changes without code meaning            |
| `refactor` | A change that neither fixes a bug nor adds a feature |
| `perf`     | A change that improves performance                 |
| `test`     | Adding or correcting tests                         |
| `build`    | Changes to the build system or dependencies        |
| `ci`       | Changes to CI configuration                        |
| `chore`    | Other changes that don't modify src or test files  |

### Updating the changelog

The changelog is generated automatically by Commitizen from the commit
history — do not edit it by hand.

When commits are pushed on `main`, a GitHub action opens or updates a pull
request which bumps the version and updates the changelog. Once this pull
request is merged, the new version is tagged, released on GitHub and
published on PyPI. The new version depends on the commit types:

- `feat`: minor version
- `fix`, `perf` and `refactor`: patch version
- breaking change: major version

## Developing

### Set up

Install [mise](https://mise.jdx.dev/), then from the repository root:

```bash
mise install                # installs Python 3.15 and uv
uv sync                     # creates .venv and installs all dependencies
uv run pre-commit install   # installs the git hooks, commit message check included
```

Run the test suite:

```bash
uv run pytest
```
