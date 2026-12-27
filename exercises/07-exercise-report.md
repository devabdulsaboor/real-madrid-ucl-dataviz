# Log of My Tests with Tools

**Project work:** Real Madrid’s 2015–16 to 2017–18 UEFA Champions League campaigns.  
**Data:** Cleaned v4 datasets (`rm_matches_v4.csv` and `rm_goals_v4.csv`).  
**Questions:** Overall goal-scoring/conceding timing and positional roles (Q1), 15-minute scoring vs. conceding profile (Q2), Group Stage vs. Knockout Rounds timing (Q3), and scoring timing across playing positions (Q4).

**Data privacy & exports:** All tests were executed locally in Python (`matplotlib`, `seaborn`, `plotly`), so no dataset was uploaded to external online services. Static charts were exported as high-resolution PNGs (`300 dpi`) and interactive charts as standalone HTML files.

**Where the results are:** Folder `tests/` (exploratory/dropped tests and initial paper sketch) and `chart-data/` (final selected figures kept for the project work).

## The Log

| Date | Tool or library (version, if known) | What I tried (chart and data) | Result (file or link) | Kept or dropped, and why |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-27 | Paper and pencil | Hand sketch of grouped bars for Scored vs. Conceded share (%) across 15-min intervals (Q2) and multi-line trajectories by playing position (Q4). | [tests/01-sketch.jpg](tests/01-sketch.jpg) | **Kept:** Serves as the visual plan for all subsequent library tests. |
| 2026-12-27 | Python, Seaborn 0.13.2 & Matplotlib 3.11.0 | Grouped bar chart of Scored vs. Conceded goal shares (%) across 7 chronological intervals (`1–15` to `91–120`), with direct bar labels and takeaway title (Q2). | [chart-data/q2_seaborn.png](chart-data/q2_seaborn.png) | **Kept:** Clean `300 dpi` static figure; clearly highlights the 76–90' scoring peak (22.68%) vs. 16–30' conceding peak (25.0%) and ensures two distinct libraries are used in the project work. |
| 2026-12-27 | Python, Plotly 6.7.0 | Interactive grouped bar chart for Scored vs. Conceded goal shares (%) across time intervals (Q2). | [tests/q2_plotly.html](tests/q2_plotly.html) | **Dropped:** Redundant with `q2_seaborn.png`; static bar labels communicated the baseline distribution faster without needing hover tooltips, and keeping Seaborn satisfies the multi-library requirement. |
| 2026-12-27 | Python, Plotly 6.7.0 | Faceted grouped bar chart (`facet_col="phase"`) comparing Scored vs. Conceded across Group Stage and Knockout Rounds (Q3). | [tests/03-plotly-q3-faceted.html](tests/03-plotly-q3-faceted.html) | **Dropped:** Included conceded goals when Q3 specifically investigates Real Madrid's *scoring* timing; side-by-side facets made direct interval comparison harder. |
| 2026-12-27 | Python, Plotly 6.7.0 | Single-panel grouped bar chart comparing Group Stage vs. Knockout Rounds for Real Madrid scored goals only (`q3_pct`), with unified hover tooltips (Q3). | [chart-data/q3_plotly.html](chart-data/q3_plotly.html) | **Kept:** Directly answers Q3 on a single shared axis, highlighting the Knockout scoring surge in 76–90' (26.7%, 12 goals) vs. earlier Group Stage peaks (21.1% in 16–30' and 46–60'). |
| 2026-12-27 | Python, Plotly 6.7.0 | Grouped bar chart of scoring share (%) across 7 time intervals for Forwards, Midfielders, and Defenders (Q4). | [tests/04-plotly-q4-grouped-bars.html](tests/04-plotly-q4-grouped-bars.html) | **Dropped:** 21 narrow bars created visual clutter and made it difficult to track each position's wave across match intervals. |
| 2026-12-27 | Python, Plotly 6.7.0 | Multi-series line chart with markers (`Okabe-Ito` colorblind-safe palette) showing scoring share (%) by `position_group` across chronological intervals, excluding own goals (Q4). | [chart-data/q4_plotly.html](chart-data/q4_plotly.html) | **Kept:** Clearly reveals the positional waves—Defenders spiking in 31–45' (27.27%, 3/11), Midfielders leading 46–75' (30.0%, 3/10 in each window), and Forwards dominating 76–90' (26.03%, 19/73) plus scoring all 3 extra-time goals in 91–120' (3/3). |
| 2026-12-27 | Python, Plotly 6.7.0 (`make_subplots`) | Two-panel synthesis dashboard combining Panel A (Scored vs. Conceded share %) and Panel B (Positional contribution to total non-own scored goals %) across all 7 intervals (Q1). | [chart-data/q1_plotly.html](chart-data/q1_plotly.html) | **Kept:** Synthesizes both dimensions of the primary research question (timing and playing positions across 2015–18) in one cohesive interactive view. |

## Summary
* **8 tests:** Two Python visualization libraries (`Seaborn 0.13.2 / Matplotlib 3.11.0` and `Plotly 6.7.0`), plus the initial paper sketch.
* **Kept for project work:** [chart-data/q2_seaborn.png](chart-data/q2_seaborn.png) (`Seaborn / Matplotlib`), and [chart-data/q1_plotly.html](chart-data/q1_plotly.html), [chart-data/q3_plotly.html](chart-data/q3_plotly.html), [chart-data/q4_plotly.html](chart-data/q4_plotly.html) (`Plotly`)—satisfying the requirement of at least two different visualization tools/libraries.
* **Dropped with reasons:** [tests/q2_plotly.html](tests/q2_plotly.html), [tests/03-plotly-q3-faceted.html](tests/03-plotly-q3-faceted.html), and [tests/04-plotly-q4-grouped-bars.html](tests/04-plotly-q4-grouped-bars.html).

**Use of AI in these tests:** In Tests 2–8, I used an AI assistant to propose alternative chart layouts (e.g., grouped bars vs. multi-line charts for Q4, and a two-panel synthesis layout for Q1) and to generate/refine plotting syntax (Allowed/Encouraged, Visualize phase). I verified all plotted values against my previously validated EDA crosstab tables (`q2_pct`, `q3_pct`, `q4_pct`), fixed variable names (`position_group`, `phase`, `position_goals`), enforced chronological interval sorting (`1–15` to `91–120`), and merged counts explicitly on keys.
