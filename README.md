# Carbon Toll · Finland

Travel-related carbon emissions in Finland: where they arise, who produces them, and who bears their cost.

A short website that tells how Finland counts, prices and models its transport emissions, what the MAPICO project at Aalto University added with trip-level estimates, and which questions remain open for planners. It is written in an icon-based teaching style, with little text, and every number on it comes from a paper or report listed on the References page.

## Build it on this computer

```
python -m venv .venv
.venv\Scripts\activate            (Windows)   or   source .venv/bin/activate
pip install -r docs/requirements.txt
sphinx-build -b html docs docs/_build/html
```

Then open `docs/_build/html/index.html`.

## Publish it

1. Create a repository under your GitHub account and push this folder.
2. On readthedocs.org, import the repository. The file `.readthedocs.yaml` tells Read the Docs how to build it.

## Before publishing

- Check your profile links on `docs/goal.md` (taken from your master profile).
- The motivation figures (`docs/motivation.md`) were checked on 6 December 2026; Statistics Finland's 2025 figures are preliminary and will be revised (March 2027).
- The two figures in `docs/_static/figs/` were drawn for this site from the interview study notes; the MAPICO numbers are those printed in the published papers and the public preprint. The destination paper is mentioned only as in preparation.

## Explanation windows

Words with a small ⓘ open an explanation window (models, datasets, terms). Each explanation is a normal page in `docs/explain/` and is written once; every page links to the same entry. After the build, `docs/_ext/explain_bundle.py` copies the explanations into `_static/explain_data.js`, and `_static/explain.js` opens them in a dialog (click, touch or keyboard; Esc or × closes it and returns to the same place; links inside open further explanations with a Back button). Without JavaScript the links open the explanation pages. To add an entry: write `docs/explain/<name>.md`, add it to the toctree in `docs/explain/index.md`, and link to it with `[text](explain/<name>.md){.explain}`.

## Licence

Code (`docs/conf.py`, CSS, build files): MIT, see `LICENSE`. Text, tables and drawn figures: CC BY 4.0, see `LICENSE-CONTENT.md`. The Aalto University logo and the MAPICO logo and banners are not covered by either licence. This is the same pair of licences as the MAPICO Mobility Explorer (code MIT, data CC BY 4.0).

## Pages

| Page | Question it answers |
|---|---|
| `motivation.md` | Why does it matter: five problems in Finland? |
| `problem.md` | What do planners need, and what does each data source lack? |
| `finland.md` | What has Finland done, 1990–2028? |
| `economics.md` | How does economics value and price transport emissions? |
| `data.md` | What data exist, who holds them, open or paid? |
| `models.md` | How does Finland count and forecast emissions? |
| `mapico.md` | What did MAPICO add? |
| `carbon_budget.md` | Can everyday travel fit a 2030 carbon budget? |
| `ongoing.md` | What are we building next? |
| `unresolved.md` | What is still open? |
| `goal.md` | What do I want to do next? |
| `references.md` | Where does every number come from? |
| `credits.md` | Who did the work, who funded it? |
| `licence.md` | What may others reuse? |
