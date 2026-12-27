# Log of My Tests with Tools

**Project work:** Real Madrid’s 2015–16 to 2017–18 UEFA Champions League campaigns.  
**Data:** Cleaned v4 datasets (`matches_cleaned_v4.csv` and `goals_cleaned_v4.csv`).  
**Questions:** Overall goal-scoring/conceding timing across 15-minute intervals (Q2), Group Stage vs. Knockout Rounds (Q3), and scoring timing across playing positions (Q4).

**Data privacy & exports:** All tests below were run locally in Python (`matplotlib`, `seaborn`, `plotly`), so no data was uploaded to external servers. Static charts were exported as high-resolution PNGs (`300 dpi`) and interactive charts as standalone HTML files.

**Where the results are:** Folder `tests/` (and final selected figures in `chart-data/`).

## The Log

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
| :--- | :--- | :--- | :--- | :--- |
| YYYY-MM-DD | Paper and pencil | Sketch of grouped bars for Scored vs. Conceded share (%) across 15-min intervals (Q2) and line trends by playing position (Q4). | `tests/01-sketch.jpg` | **Kept:** Serves as the visual plan for the subsequent library tests. |
| YYYY-MM-DD | Python, Seaborn & Matplotlib | Grouped bar chart of Scored vs. Conceded goal shares (%) across 7 time intervals (`1–15` to `91–120`), with takeaway title and direct bar labels (Q2). | `chart-data/q2_seaborn.png` | **Kept:** Clean, static publication quality; immediately shows the 76–90' scoring peak (22.7%) vs. 16–30' conceding peak (25.0%). |
| YYYY-MM-DD | Python, Plotly Express | Faceted grouped bar chart (`facet_col="phase"`) comparing Scored vs. Conceded across Group Stage and Knockout Rounds (Q3). | `tests/02-plotly-q3-faceted.html` | **Dropped:** Included conceding goals when Q3 specifically asks about Real Madrid's *scoring* timing; side-by-side facets made direct interval comparison harder. |
| YYYY-MM-DD | Python, Plotly Express | Single-panel grouped bar chart comparing Group Stage vs. Knockout Rounds for Real Madrid scored goals only (`q3_pct`), with unified hover tooltips (Q3). | `chart-data/q3_plotly.html` | **Kept:** Directly answers Q3 on a single shared axis, clearly highlighting the Knockout peak in 76–90' (26.7%). |
| YYYY-MM-DD | Python, Plotly Express | Grouped bar chart of scoring share (%) across 7 time intervals for Forwards, Midfielders, and Defenders (Q4). | `tests/03-plotly-q4-grouped-bars.html` | **Dropped:** 21 narrow bars created visual clutter and made it difficult to follow each position's trajectory across the match. |
| YYYY-MM-DD | Python, Plotly Express | Multi-series line chart with markers (`Okabe-Ito` colorblind-safe palette) showing scoring share (%) by playing position across chronological intervals, excluding own goals (Q4). | `chart-data/q4_plotly.html` | **Kept:** Clearly reveals the positional waves (Defenders spiking in 31–45', Midfielders in 46–75', Forwards dominating 76–120') without clutter. |

## Summary
* **6 tests:** Two visualization libraries (`Seaborn/Matplotlib` and `Plotly`), plus the initial paper sketch.
* **Kept for project work:** Q2 (`Seaborn/Matplotlib`), Q3 (`Plotly`), and Q4 (`Plotly`)—satisfying the requirement of at least two different visualization libraries.
* **Dropped with reasons:** `tests/02-plotly-q3-faceted.html` and `tests/03-plotly-q4-grouped-bars.html`.

**Use of AI in these tests:** In Tests 2–6, I used an AI assistant to propose alternative chart types (e.g., comparing grouped bars vs. multi-line charts for Q4) and to generate/refine Python plotting syntax (Allowed/Encouraged, Visualize phase). I verified every chart against my previously validated EDA crosstab tables (`q2_pct`, `q3_pct`, `q4_pct`) and corrected column names, chronological interval sorting, and own-goal exclusions.

