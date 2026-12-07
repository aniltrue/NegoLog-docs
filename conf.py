"""
    Sphinx configuration of NegoLog documentation.

    Build from the repository root (the output is written into *docs/*):
        python -m sphinx -b html -d build/doctrees docs_src docs
"""

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
os.chdir(ROOT)  # Agents and domains are loaded relative to the repository root

# -- Project information -----------------------------------------------------

project = "NegoLog"
author = "Anıl Doğru, Mehmet Onur Keskin, Reyhan Aydoğan"
copyright = "2024-2026, Anıl Doğru, Mehmet Onur Keskin & Reyhan Aydoğan"
version = "2.0"
release = "2.0.0"

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.githubpages",
    "sphinx_copybutton",
    "myst_parser",
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "README.md"]
templates_path = []

myst_heading_anchors = 3

autodoc_member_order = "bysource"
autodoc_typehints = "signature"
autodoc_default_options = {"members": True, "show-inheritance": True}
autodoc_mock_imports = []

copybutton_prompt_text = r">>> |\$ |PS> "
copybutton_prompt_is_regexp = True

pygments_style = "friendly"
pygments_dark_style = "monokai"

# -- HTML output -------------------------------------------------------------

html_theme = "furo"
html_title = "NegoLog 2.0"
html_static_path = ["_static"]
html_favicon = "_static/favicon.svg"
html_css_files = ["custom.css"]
html_show_sourcelink = False
html_theme_options = {
    "source_repository": "https://github.com/aniltrue/NegoLog/",
    "source_branch": "master",
    "light_logo": "negolog-light.svg",
    "dark_logo": "negolog-dark.svg",
    "light_css_variables": {
        "color-brand-primary": "#125b80",
        "color-brand-content": "#125b80",
    },
    "dark_css_variables": {
        "color-brand-primary": "#6cb8e0",
        "color-brand-content": "#6cb8e0",
    },
    "footer_icons": [
        {
            "name": "GitHub",
            "url": "https://github.com/aniltrue/NegoLog",
            "html": '<svg stroke="currentColor" fill="currentColor" stroke-width="0" viewBox="0 0 16 16"><path '
                    'fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
                    '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53'
                    '.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 '
                    '0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36'
                    '.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 '
                    '3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 '
                    '16 8c0-4.42-3.58-8-8-8z"></path></svg>',
            "class": "",
        },
    ],
}


def namespace_citations(_app, _what, name, _obj, _options, lines):
    """
        The docstrings of different classes may use the same citation label (e.g., *[Baarslag2013]*). This method
        makes the labels unique for each documented object to avoid duplicate citation warnings.
    """
    prefix = name.replace(".", "-")
    labels = []

    for line in lines:
        match = re.match(r"^\s*\.\. \[([A-Za-z][\w-]*)\]", line)

        if match:
            labels.append(match.group(1))

    for index, line in enumerate(lines):
        for label in labels:
            line = line.replace(f"[{label}]", f"[{prefix}-{label}]")

        lines[index] = line


def setup(app):
    app.connect("autodoc-process-docstring", namespace_citations)
