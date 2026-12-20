"""Sphinx configuration for the virtual scanner."""

import os

project = "Pulserver Virtual Scanner"
author = "Pulserver contributors"
copyright = "2024–2026, Pulserver contributors"
release = version = os.getenv("PULSERVER_DOCS_RELEASE", "latest")
extensions = [
    "myst_parser",
    "sphinx_copybutton",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]
exclude_patterns = ["build", "_build"]
myst_enable_extensions = ["colon_fence", "deflist", "dollarmath", "linkify"]
napoleon_numpy_docstring = True
napoleon_use_ivar = False
autodoc_member_order = "bysource"
autodoc_typehints = "none"
html_theme = "sphinx_book_theme"
PAGES = "https://pulserver.github.io/pulserver-virtual-scanner"
html_theme_options = {
    "repository_url": "https://github.com/pulserver/pulserver-virtual-scanner",
    "repository_branch": "main",
    "path_to_docs": "docs",
    "use_repository_button": True,
    "use_issues_button": True,
    "use_edit_page_button": True,
    "home_page_in_toc": True,
    "switcher": {"json_url": f"{PAGES}/versions.json", "version_match": release},
    "check_switcher": False,
    "show_version_warning_banner": True,
    "navbar_persistent": [],
    "max_navbar_depth": 3,
    "show_navbar_depth": 1,
}
html_sidebars = {"**": ["navbar-logo.html", "icon-links.html",
                          "version-switcher.html", "search-button-field.html",
                          "sbt-sidebar-nav.html"]}
html_baseurl = f"{PAGES}/{os.getenv('PULSERVER_DOCS_VERSION', 'latest')}/"
html_title = "Pulserver Virtual Scanner"
html_static_path = ["_static"]
html_css_files = ["pulserver.css"]


def _compact_signature(_app, what, _name, _obj, _options, signature, _return_annotation):
    """Use NumPy-style docstrings for callable arguments, defaults and types."""
    if signature is not None and what in {"function", "method", "class", "exception"}:
        return "()", None
    return None


def setup(app):
    app.connect("autodoc-process-signature", _compact_signature)
