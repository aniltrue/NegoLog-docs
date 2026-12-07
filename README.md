# NegoLog documentation source

Sphinx source of the NegoLog documentation. The built HTML is written into `docs/` (served by GitHub Pages), so
only `docs/` is needed to read the documentation. This folder is the [NegoLog-docs](https://github.com/aniltrue/NegoLog-docs) repository, linked into
NegoLog as an optional Git submodule that is not downloaded by default:

```sh
git submodule update --init --checkout docs_src
```

## Build

Install the documentation tools (`./install.sh --docs`, `.\install.ps1 -Docs` or `python -m pip install -e ".[docs]"`),
then run from the repository root:

```sh
python -m sphinx -b html -d build/doctrees docs_src docs
```

`build/` is ignored by Git. For a clean rebuild, delete `docs/` and `build/doctrees` first. Use `-W --keep-going` to
treat the warnings as errors (as in the documentation workflow).

## Structure

| Path | Content |
| --- | --- |
| `conf.py` | Sphinx configuration (Furo theme, autodoc, MyST for Markdown) |
| `index.rst` | Landing page |
| `getting_started/` | Installation, quickstart and core concepts |
| `user_guide/` | Configuration, results, components, domains and Web UI |
| `tutorials/` | Step-by-step tutorials (agent, opponent model, logger, pairing scheme, log analysis, domain generation, Python API) |
| `api/` | API reference generated from the docstrings via autodoc |
| `changelog.md` | Includes `../CHANGELOG.md` |
| `_static/` | `custom.css`, `workflow.png`, the logos `negolog-light.svg` / `negolog-dark.svg` and `favicon.svg` (the README uses `docs/_static/workflow.png` and the logos) |

The API pages list the modules explicitly. When a module or an agent is added, add it to the corresponding page in
`api/`. The code examples in the tutorials were run against the current version; please re-run them after an API
change.
