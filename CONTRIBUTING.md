# Contributing

Create a focused branch from `develop` and describe the motivation and verification steps in your pull request. Use English in technical documentation, code comments, docstrings, and commits. Add a regression test when changing behavior.

Install the environment as described in README.md. When changing dependencies, edit `pyproject.toml` and run `python -m piptools compile --extra dev --output-file requirements.txt pyproject.toml` using 64-bit Windows and CPython 3.12 to match CI. Review the lock diff and run the checks in README.md before requesting review.

Document dataset provenance, license, splits, and seeds in experiment records. Commit only inputs and outputs approved for version control.
