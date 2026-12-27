# Log of My Tests with Tools

**Project work:** Real Madrid’s 2015–16 to 2017–18 UEFA Champions League campaigns.  
**Repository:** [Real Madrid UCL Data Visualisation](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz)  
**Data:** Cleaned v4 datasets (`rm_matches_v4.csv` and `rm_goals_v4.csv`).  
**Questions:** Overall goal-scoring/conceding timing and positional roles (Q1), 15-minute scoring vs. conceding profile (Q2), Group Stage vs. Knockout Rounds timing (Q3), and scoring timing across playing positions (Q4).

**Data privacy & exports:** All tests were executed locally in Python (`matplotlib`, `seaborn`, `plotly`), so no dataset was uploaded to external online services. Static charts were exported as high-resolution PNGs (`300 dpi`) and interactive charts as standalone HTML files.

**Where the results are:** The repository's `tests/` folder contains the initial paper sketch and alternative charts that were dropped. The `chart-data/` folder contains the final selected figures kept for the project work.

## The Log

| **Date** | **Tool or library (version, if known)** | **What I tried (chart and data)** | **Result (file or link)** | **Kept or dropped, and why** |
|---|---|---|---|---|
| 2026-12-27 | Paper and pencil | Hand sketch of grouped bars for Scored vs. Conceded share (%) across 15-minute intervals (Q2) and multi-line charts by playing position (Q4). | [tests/01-sketch.jpg](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/tests/01-sketch.jpg) | **Kept:** Served as the initial visual plan for the subsequent library tests. |
| 2026-12-27 | Python, Seaborn 0.13.2 & Matplotlib 3.11.0 | Grouped bar chart of Scored vs. Conceded goal shares (%) across seven chronological intervals (`1–15` to `91–120`), with direct bar labels and a takeaway title (Q2). | [chart-data/q2_seaborn.png](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/chart-data/q2_seaborn.png) | **Kept:** Clean `300 dpi` static figure; clearly highlights the 76–90' scoring peak (22.68%) vs. 16–30' conceding peak (25.0%). |
| 2026-12-27 | Python, Plotly 6.7.0 | Interactive grouped bar chart for Scored vs. Conceded goal shares (%) across time intervals (Q2). | [tests/q2_plotly.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/tests/q2_plotly.html) | **Dropped:** Redundant with `q2_seaborn.png`; static bar labels communicated the baseline distribution more directly without requiring hover tooltips. |
| 2026-12-27 | Python, Plotly 6.7.0 | Faceted grouped bar chart (`facet_col="phase"`) comparing Scored vs. Conceded across Group Stage and Knockout Rounds (Q3). | [tests/03-plotly-q3-faceted.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/tests/03-plotly-q3-faceted.html) | **Dropped:** Included conceded goals even though Q3 specifically investigates Real Madrid's scoring timing. The side-by-side facets also made direct interval comparison less convenient. |
| 2026-12-27 | Python, Plotly 6.7.0 | Single-panel grouped bar chart comparing Group Stage vs. Knockout Rounds for Real Madrid scored goals only (`q3_pct`), with unified hover tooltips (Q3). | [chart-data/q3_plotly.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/chart-data/q3_plotly.html) | **Kept:** Directly answers Q3 on a single shared axis, highlighting the Knockout scoring peak in 76–90' (26.7%, 12 goals) and the Group Stage peaks in 16–30' and 46–60' (21.1% each). |
| 2026-12-27 | Python, Plotly 6.7.0 | Grouped bar chart of scoring shares (%) across seven time intervals for Forwards, Midfielders, and Defenders (Q4). | [tests/04-plotly-q4-grouped-bars.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/tests/04-plotly-q4-grouped-bars.html) | **Dropped:** The 21 narrow bars created visual clutter and made it difficult to track each position's pattern across match intervals. |
| 2026-12-27 | Python, Plotly 6.7.0 | Multi-series line chart with markers (Okabe-Ito colourblind-safe palette) showing scoring shares (%) by `position_group` across chronological intervals, excluding own goals (Q4). | [chart-data/q4_plotly.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/chart-data/q4_plotly.html) | **Kept:** Reveals positional patterns: Defenders peak in 31–45' (27.27%, 3/11), Midfielders in 46–60' and 61–75' (30.0%, 3/10 in each interval), and Forwards in 76–90' (26.03%, 19/73). Forwards also scored all three extra-time goals (3/3). |
| 2026-12-27 | Python, Plotly 6.7.0 (`make_subplots`) | Two-panel synthesis dashboard combining Panel A (Scored vs. Conceded share %) and Panel B (scoring-time distribution within each playing position, excluding own goals) across all seven intervals (Q1). | [chart-data/q1_plotly.html](https://github.com/devabdulsaboor/real-madrid-ucl-dataviz/blob/main/chart-data/q1_plotly.html) | **Kept:** Synthesizes both dimensions of the primary research question—goal timing and playing positions—across the three campaigns in one cohesive interactive view. |

## Summary

- **8 documented activities:** One initial paper sketch and seven chart experiments.
- **Two visualisation tool groups:** Seaborn/Matplotlib (Seaborn 0.13.2 and Matplotlib 3.11.0) and Plotly 6.7.0.
- **Kept for project work:** Q2 – Seaborn/Matplotlib; Q1, Q3 and Q4 – Plotly. These satisfy the requirement to use at least two different visualisation tools.
- **Dropped alternatives:** Q2 Plotly, Q3 faceted Plotly and Q4 grouped-bar Plotly. Their files are retained in `tests/` as evidence of the alternatives considered.

**Use of AI in these tests:** In the chart experiments, I used an AI assistant to propose alternative chart layouts (e.g. grouped bars vs. multi-line charts for Q4, and a two-panel synthesis layout for Q1) and to generate or refine plotting syntax (Allowed/Encouraged, Visualise phase). I verified the plotted values against my previously validated EDA crosstab tables (`q2_pct`, `q3_pct`, `q4_pct`), corrected variable names (`position_group`, `phase`, `position_goals`), enforced chronological interval sorting (`1–15` to `91–120`), and merged counts explicitly using matching keys.