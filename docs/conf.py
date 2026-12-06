# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
try:
    import sage.all  # noqa: F401
    HAVE_SAGE = True
except ImportError:
    # Building without SageMath (e.g. on GitHub Actions): autodoc only needs
    # the docstrings, so Sage is replaced by mock objects.
    HAVE_SAGE = False

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + "/.."))

# -- Project information -----------------------------------------------------

project = "CPoly"
copyright = "2026"
author = "Emanuel Roth"
# The full version, including alpha/beta/rc tags
release = "1.0"

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.mathjax",
    "sphinx.ext.todo",
    "sphinx.ext.viewcode",
    "sphinxcontrib.inkscapeconverter",
]

mathjax_path = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
mathjax3_config = {
    "tex": {
        "inlineMath": [["$", "$"], ["\\(", "\\)"]],
        "displayMath": [["$$", "$$"], ["\\[", "\\]"]],
        "linebreaks": {
            "automatic": True
        }
    }
}

latex_engine = "lualatex"
latex_elements = {
    # The toctree in index.rst uses :maxdepth: 1, which Sphinx turns into
    # \setcounter{tocdepth}{0} (chapters only). Also list the three sections
    # (Defining / Stability conditions / Special and Jordan-Hölder facets)
    # in the PDF's table of contents.
    "tableofcontents": r"\setcounter{tocdepth}{1}\sphinxtableofcontents",
}

# Add any paths that contain templates here, relative to this directory.
templates_path = ["_templates"]

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_title = "CPoly"
html_theme = "furo"
html_static_path = ["_static"]
html_css_files = [
    "custom.css",
]
# Remembers the light/dark theme across pages when the HTML is opened from disk.
html_js_files = [
    "theme-persist.js",
]
html_theme_options = {
    "light_logo": "cpolylogo.svg",
    "dark_logo": "cpolylogodark.svg",
    "sidebar_hide_name": True,
}
html_favicon = "_static/favicon.ico"
# Furo's default left sidebar, plus a "Home" link (_templates/sidebar/home.html)
# just below the search box.
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/home.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/variant-selector.html",
    ]
}
html_show_sourcelink = False
viewcode_follow_imported_members = False
if not HAVE_SAGE:
    autodoc_mock_imports = ["sage"]
autodoc_default_options = {
    "members": True,
    "inherited-members": True,
    "show-inheritance": True,
}
# Show "degree()" instead of "RootSystem.degree()" in the right-hand
# table of contents, so the entries fit in the sidebar.
toc_object_entries_show_parents = "hide"
