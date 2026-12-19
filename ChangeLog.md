# Python library to read Component License Information (CLI) files

## NEXT

* Replace our older own serialization to handle CDATA with a more future-proof version.
* Update dependencies.
* `__version__` is now a string (e.g. `"2.0.2"`) taken from the package metadata,
  the version is only maintained in `pyproject.toml`.
* Python 3.11 is now the minimum supported version (tested with 3.11 to 3.14).
* fix: text containing the CDATA end marker `]]>` no longer produces invalid XML.
* fix: tags are now stripped, i.e. `a, b` yields `["a", "b"]`.
* fix: importing `cli_support` no longer changes the global behavior of `xml.etree.ElementTree`.

## V2.0.2

* do not add empty acknowledgments, files and filehashes.

## V2.0.1

* remove requests dependency (has never been used...).

## V2.0.0

* add CLI write functionality.
* add type information

## V1.3 (2023-01-10)

* relicensed to MIT.
* unit tests added.

## V1.2

* moved from `pipenv` to `poetry`.

## V1.1 (2019-09-29)

* more stable CLI file reading.

## V1.0 (2019-08-27)

* first version available on BT-Artifactory.
