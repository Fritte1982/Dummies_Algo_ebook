# Dummies_Algo_ebook

![PyPI version](https://img.shields.io/pypi/v/Dummies_Algo_ebook.svg)

* learn algos with dummie-franchise-book

* [GitHub](https://github.com/Fritte1982/Dummies_Algo_ebook/) | [PyPI](https://pypi.org/project/Dummies_Algo_ebook/) | [Documentation](https://Fritte1982.github.io/Dummies_Algo_ebook/)
* Created by [Richard Bieligk](https://audrey.feldroy.com/) | GitHub [@Fritte1982](https://github.com/Fritte1982) | PyPI [@richard1982](https://pypi.org/user/richard1982/)
* MIT License

## Features

* TODO

## Documentation

Documentation is built with [Zensical](https://zensical.org/) and deployed to GitHub Pages.

* **Live site:** https://Fritte1982.github.io/Dummies_Algo_ebook/
* **Preview locally:** `just docs-serve` (serves at http://localhost:8000)
* **Build:** `just docs-build`

API documentation is auto-generated from docstrings using [mkdocstrings](https://mkdocstrings.github.io/).

Docs deploy automatically on push to `main` via GitHub Actions. To enable this, go to your repo's Settings > Pages and set the source to **GitHub Actions**.

## Development

To set up for local development:

```bash
# Clone your fork
git clone git@github.com:your_username/Dummies_Algo_ebook.git
cd Dummies_Algo_ebook

# Install in editable mode with live updates
uv tool install --editable .
```

This installs the CLI globally but with live updates - any changes you make to the source code are immediately available when you run `dummies_algo_ebook`.

Run tests:

```bash
uv run pytest
```

Run quality checks (format, lint, type check, test):

```bash
just qa
```

## Author

Dummies_Algo_ebook was created in 2026 by Richard Bieligk.

Built with [Cookiecutter](https://github.com/cookiecutter/cookiecutter) and the [audreyfeldroy/cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage) project template.
