# AGENTS.md

This file provides guidance to AI when working with code in this repository.

## Project Overview

Python library (`cli_support`) for reading and writing Component License Information (CLI)
XML files, used by FOSSology and SW360. Published on PyPI as `cli-support`.
The library has no runtime dependencies - only the Python standard library.

## Build & Development

Uses [Poetry](https://python-poetry.org/) (>= 2.2) for dependency management and building.
`pyproject.toml` uses the standard `[project]` table (PEP 621), an SPDX license expression
(PEP 639) and `[dependency-groups]` (PEP 735) for the dev dependencies.

```shell
poetry install          # install dependencies
poetry build            # build package to dist/
poetry lock             # refresh poetry.lock after changing pyproject.toml
```

- Do not delete or overwrite existing files in `dist/` - they are release artifacts.
- The package version is only maintained in `pyproject.toml`. `cli_support.__version__` reads
  it at runtime from the installed package metadata - do not hard-code a version anywhere else.
- Record user-visible changes in `ChangeLog.md` under the `## NEXT` section.

## Testing

```shell
poetry run pytest                          # run all tests
poetry run pytest tests/test_cli_clifile.py  # run a single test file
poetry run pytest -k "test_name"           # run a specific test

# with coverage
poetry run coverage run -m pytest
poetry run coverage report -m --omit "*/site-packages/*.py"
```

- Tests are `unittest.TestCase` classes, run with pytest.
- Test XML fixtures live in `tests/fixtures/`.
- Write tests use a temporary `dummy.xml` and delete it afterwards (use `try`/`finally`).
- Every bug fix should come with a regression test that fails without the fix.

## Linting & Type Checking

```shell
poetry run flake8 .                     # lint (CI checks E9,F63,F7,F82 as errors)
poetry run isort . --check-only --diff  # import order (`poetry run isort .` to fix)
poetry run ruff check .                 # ruff lint (E, F, UP, B, I rules; line-length 120)
poetry run mypy .                       # strict type checking (excludes /tests)
npx -q markdownlint-cli *.md            # markdown lint (line length 100)
```

`RunChecks.ps1` runs all of these checks in one go.

- Mypy is configured in strict mode in `pyproject.toml`. The `/tests` directory is excluded
  from type checking.
- flake8 is configured in `tox.ini`, ruff, isort and mypy in `pyproject.toml`.
- Minimum supported Python version is 3.11. For type hints keep using `typing`
  (`List[str]`, `Optional[str]`), not built-in generics. The corresponding ruff rules
  (UP006, UP007, UP035) are disabled on purpose - do not "modernize" the type hints.

## Naming Conventions

- Follow PEP 8 naming conventions
- Use ALL_CAPS for constants

## Code Quality

- Use meaningful variable and function names that clearly describe their purpose
- Include helpful comments for complex logic
- Add error handling for user inputs and API calls
- Use type hints throughout the codebase for better IDE support
- Include docstrings for all public methods

## Architecture

- `cli_support/CLI.py` — `CliFile`: top-level class that reads/writes CLI XML files. Entry point
  for the library. Writing always produces the current CLI format version (`Version="1.6"`),
  even if an older version was read.
- `cli_support/xml_base.py` — `XmlBase`: base class providing CDATA serialization and XML
  helpers (`get_value()`, `bool2str()`, `parse_tags()`).
  - ElementTree cannot write CDATA, so `CDATA()` creates marker elements and
    `serialize_with_cdata()` turns them into CDATA sections (via placeholders that are replaced
    after standard serialization). It escapes `]]>` by splitting the section. Do not patch
    `xml.etree.ElementTree` globally.
  - `parse_tags()` is the single place for parsing tag lists (comma separated, otherwise
    whitespace separated; entries are stripped and empty entries dropped).
- `cli_support/cli_file_item_base.py` — shared base for items that have files/hashes (licenses,
  copyrights, etc.).
- Each CLI XML section maps to its own class: `CliLicense`, `CliCopyright`, `CliObligation`,
  `CliExportRestriction`, `CliExternalId`, `CliIrrelevantFiles`, `CliAssessmentSummary`,
  `CliGeneralInformation`.
- All section classes implement `_read_from_element()` and `_append_to_xml()` for XML
  round-tripping.
- `cli_support/license_tools.py` — `LicenseTools`: utility functions for license processing.
- `show_licenses.py` — demo script showing library usage.
- `SBOM/sbom.cdx.json` — CycloneDX SBOM of the project.

## CI

Two GitHub Actions workflows run on push/PR:

- **Static checks** (`python-package.yml`): flake8 + isort + ruff + mypy across Python 3.11–3.14
- **Unit tests** (`unit-test.yml`): pytest + coverage across Python 3.11–3.14

- GitHub Actions are pinned to full commit SHAs with the version as comment
  (`uses: actions/checkout@<sha>  # v4.4.0`). Keep it that way for new actions.
- Dependabot (`.github/dependabot.yml`) opens weekly, grouped update PRs for the GitHub Actions
  and the Poetry dependencies.
