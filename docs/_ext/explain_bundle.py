"""Bundle the explanation pages (docs/explain/*.md) for the pop-up windows.

After the HTML build, the main content of every page in explain/ is copied into
_static/<explain_data_file> (set in conf.py; its name carries a content hash so that
browsers do not keep an old copy) as window.EXPLAIN_DATA = {key: {title, html}}. The pop-up
script (_static/explain.js) reads that object, so explanations also work when the
site is opened from local files, without a server. The explain/*.html pages stay
as normal pages: they are the fallback when JavaScript is off.
"""
import json
import re
from pathlib import Path

MAIN = re.compile(r'<article role="main" id="furo-main-content">(.*?)</article>', re.S)
TITLE = re.compile(r"<h1>(.*?)<a class=\"headerlink\"", re.S)
TAGS = re.compile(r"<[^>]+>")


def bundle(app, exception):
    if exception or app.builder.format != "html":
        return
    out = Path(app.outdir)
    data = {}
    for page in sorted((out / "explain").glob("*.html")):
        if page.stem == "index":
            continue
        html = page.read_text(encoding="utf-8")
        m = MAIN.search(html)
        if not m:
            continue
        body = m.group(1)
        t = TITLE.search(body)
        title = TAGS.sub("", t.group(1)).strip() if t else page.stem
        body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
        data[page.stem] = {"title": title, "html": body.strip()}
    js = "window.EXPLAIN_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n"
    (out / "_static" / app.config.explain_data_file).write_text(js, encoding="utf-8")


def setup(app):
    app.add_config_value("explain_data_file", "explain_data.js", "html")
    app.connect("build-finished", bundle)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
