"""Sphinx configuration of the website.

Build on this computer:  pip install -r docs/requirements.txt
                         sphinx-build -b html docs docs/_build/html
The pages are Markdown (MyST); nothing is executed during the build.
"""
import os, sys
sys.path.insert(0, os.path.abspath("_ext"))

project = "Carbon Toll · Finland"
author = "Subhrasankha Dey"
copyright = "2026, Subhrasankha Dey · code MIT, text CC BY 4.0"
html_show_sphinx = False   # Sphinx and Furo are credited on the Credits page instead of every footer
release = "2026.12"

extensions = ["myst_parser", "sphinx_design", "explain_bundle"]
myst_enable_extensions = ["colon_fence", "deflist", "attrs_inline", "attrs_block"]
myst_heading_anchors = 3

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "requirements.txt", "_legend.md", "_ext"]
html_theme = "furo"
html_title = "Carbon Toll · Finland"
html_static_path = ["_static"]
html_css_files = ["site.css"]
# The explanation bundle is written after the build by _ext/explain_bundle.py, so Sphinx cannot add its
# own version tag. Its file name carries a hash of docs/explain/*.md instead: when an explanation changes,
# the name changes and browsers fetch the new file rather than an old cached copy.
import glob, hashlib
_here = os.path.dirname(os.path.abspath(__file__))
_explain_v = hashlib.md5(b"".join(open(f, "rb").read() for f in sorted(glob.glob(os.path.join(_here, "explain", "*.md"))))).hexdigest()[:8]
explain_data_file = f"explain_data_{_explain_v}.js"
html_js_files = [explain_data_file, "explain.js", "links.js"]
html_logo = "_static/brand/logo.svg"
html_favicon = "_static/brand/logo.svg"
html_theme_options = {
    "navigation_with_keys": True,
    "light_css_variables": {"color-brand-primary": "#1E6B4F", "color-brand-content": "#1E6B4F"},
    "dark_css_variables": {"color-brand-primary": "#8FD1B3", "color-brand-content": "#8FD1B3"},
}
