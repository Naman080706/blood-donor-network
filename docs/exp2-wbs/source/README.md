# Source files for Experiment 2

Everything in `docs/exp2-wbs/` is generated from the files in this folder.

| File | Role |
| --- | --- |
| `data.py` | **The one place to edit.** Work packages with O, M and P, owners, phases, locations, dependencies, milestones, COCOMO size and rate. Also computes Te, the critical path and the one-person schedule. |
| `figs.py` | Draws the four WBS trees (`.png`, `.svg`, `.drawio`), Gantt chart (`.png`, `.svg`, `.pdf`), network diagram, resource histogram. Writes `network-diagram.dot`. |
| `build_report.py` | Writes `exp2-cocomo-pert.xlsx`, `exp2-projectlibre-import.xml`, `wbs-dictionary.csv`, `schedule-data.csv` and the report text. |
| `render_report.py` | Builds `exp2-wbs-report.pdf`, `.docx` and `.md`. |
| `network-diagram.dot` | Graphviz source of the network diagram. |
| `run_all.py` | Runs the three steps in order. |

## Rebuild

1. Install Python 3.10 or later, then `pip install -r requirements.txt`.
2. Optional: install Graphviz (graphviz.org) for the network diagram.
3. `python run_all.py`

The report needs a TrueType font: Arial on Windows, Liberation Sans or DejaVu Sans on Linux.

## Editing without Python

- WBS trees: open the `.drawio` files at app.diagrams.net or in the draw.io desktop app.
- Gantt chart, histogram, trees, network: the `.svg` files open in Inkscape or draw.io; text stays editable.
- Estimates: `exp2-cocomo-pert.xlsx` has live formulas. Blue cells are inputs.
- Report: `exp2-wbs-report.docx` and `.md` are plain editable documents.
