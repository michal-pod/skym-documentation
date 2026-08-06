# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'SARU - SSH Agent Replacement Utility'
copyright = '2025-2026, Michał Podsiadlik'
author = 'Michał Podsiadlik <michal@nglab.net>'
release = '26.08'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['myst_parser']

templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = ['_static']

latex_elements = {
  'extraclassoptions': 'openany,oneside'
}

# Keep the generated LaTeX/PDF filename stable instead of deriving it from
# the human-readable project title above.
latex_documents = [
    ('index', 'SARU-ssh-agent.tex', project, author, 'manual'),
]

latex_logo = 'images/logo.png'
latex_show_urls = 'footnote'
