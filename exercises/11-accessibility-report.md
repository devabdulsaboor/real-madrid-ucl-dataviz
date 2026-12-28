# Accessibility Report

**Project work:** Real Madrid’s 2015–16 to 2017–18 UEFA Champions League campaigns (`rm_matches_v4.csv` and `rm_goals_v4.csv`).  
**Scope:** One accessibility audit block for each of the four final charts in the project work (`Q1`–`Q4`).  
**Contrast & simulation tool:** A custom Python script implementing the Web Content Accessibility Guidelines (WCAG 2.x) relative luminance formula ($L = 0.2126R + 0.7152G + 0.0722B$, threshold ≥ 4.5:1 for text and ≥ 3.0:1 for graphical parts) and full-severity linear-RGB color-blindness simulation matrices (Viénot et al., 1999).

---

## Chart 1 · Real Madrid’s 2015–18 UCL Three-Peat: Early Defensive Vulnerability (16–30’), Late Forward Dominance (76–90’) (Q1)

### 1. The chart

Before the check: [tests/q1_before_plotly.html](../tests/q1_before_plotly.html) (used `#E69F00` for Midfielders).  
After the fix: [chart-data/q1_plotly.html](../chart-data/q1_plotly.html).

### 2. Contrast

| Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
| :--- | :--- | :--- | :--- | :--- |
| Main title, subplot titles, and axis labels (text) on white | `#2A3F5F` / `#111111` on `#FFFFFF` | 18.88:1 | 4.5:1 for text | passes |
| Panel A: Scored bars on white | `#0072B2` on `#FFFFFF` | 5.19:1 | 3:1 for parts you need | passes |
| Panel A: Conceded bars on white | `#D55E00` on `#FFFFFF` | 3.87:1 | 3:1 for parts you need | passes |
| Panel B: Forward bars on white | `#0072B2` on `#FFFFFF` | 5.19:1 | 3:1 for parts you need | passes |
| Panel B: Midfielder bars on white *(before fix)* | `#E69F00` on `#FFFFFF` | **2.25:1** | 3:1 for parts you need | **does not pass** |
| Panel B: Midfielder bars on white *(after fix)* | `#A56900` on `#FFFFFF` | 4.54:1 | 3:1 for parts you need | passes |
| Panel B: Defender bars on white | `#6C757D` on `#FFFFFF` | 4.69:1 | 3:1 for parts you need | passes |
| Horizontal gridlines on white | `#EBF0F8` on `#FFFFFF` | 1.15:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

- **Colour is not the only way:** Panel A separates Scored and Conceded side-by-side in a fixed left-to-right group order, while Panel B stacks positions in a consistent bottom-to-top hierarchy (`Forward`, `Midfielder`, `Defender`) with interactive unified hover tooltips stating exact names, shares, and raw goal counts.
- **No red against green:** Uses Okabe-Ito Blue (`#0072B2`), Vermilion (`#D55E00`), Dark Amber (`#A56900`), and Slate Grey (`#6C757D`).
- **Simulation results:**

| Kind of colour-blindness | Scored / Forward (`#0072B2`) | Conceded (`#D55E00`) | Midfielder (`#A56900`) | Defender (`#6C757D`) | Contrast on white | Still distinguishable? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Protanopia (no red cones) | `#5375B5` (4.59:1) | `#817100` (4.89:1) | `#7D6D00` (5.17:1) | `#72757D` (4.61:1) | All ≥ 4.59:1 | yes: cool blue vs. olive/grey |
| Deuteranopia (no green cones) | `#3B67B1` (5.58:1) | `#9E8C00` (3.38:1) | `#8B7C05` (4.21:1) | `#70737D` (4.73:1) | All ≥ 3.38:1 | yes: deep blue vs. ochre/grey |
| Tritanopia (no blue cones) | `#008289` (4.61:1) | `#EB4050` (3.90:1) | `#B55A59` (4.59:1) | `#687777` (4.67:1) | All ≥ 3.90:1 | yes: teal vs. coral/rose/slate |

### 4. Alternative text

- **Short description:** Two-panel bar chart showing Real Madrid's 2015–18 UEFA Champions League goal timing (scored vs. conceded) and positional scoring contributions across seven match intervals. Details below.
- **Long description:** Two-panel dashboard across seven match time intervals (`1–15` to `91–120` minutes) for Real Madrid in the 2015–16 to 2017–18 UEFA Champions League. Panel A (grouped bars) compares 97 goals scored against 40 goals conceded: conceding peaks early in `16–30` minutes at 25.0% (10 goals), while scoring peaks late in `76–90` minutes at 22.68% (22 goals). Panel B (stacked bars) breaks down the 94 non-own goals scored by playing position (73 Forward, 10 Midfielder, 11 Defender), showing Forwards leading early (`1–30`) and dominating the closing `76–90` window (19 goals), while Defenders peak in `31–45` (3 goals) and Midfielders peak in `46–75` (6 goals). Opposition positional data was unavailable.

### 5. What I changed after the check

- **Panel B Midfielder bar colour (fixed):** `#E69F00` failed WCAG contrast on white (`2.25:1 < 3.0:1`). Replaced it with Dark Amber `#A56900`, raising contrast to `4.54:1` while preserving color-blind distinction.

---

## Chart 2 · Real Madrid scored most frequently in 76–90 (22.7%), while conceding most in 16–30 (25.0%) (Q2)

### 1. The chart

Before the check: [chart-data/q2_seaborn.png](../chart-data/q2_seaborn.png).  
After the fix: [chart-data/q2_seaborn.png](../chart-data/q2_seaborn.png) (no changes required; all elements passed on the initial check).

### 2. Contrast

| Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
| :--- | :--- | :--- | :--- | :--- |
| Title, axis labels, and bar percentage labels (text) on white | `#111111` on `#FFFFFF` | 18.88:1 | 4.5:1 for text | passes |
| Conceded bars on white | `#EE324E` on `#FFFFFF` | 4.04:1 | 3:1 for parts you need | passes |
| Scored bars on white | `#00529F` on `#FFFFFF` | 7.76:1 | 3:1 for parts you need | passes |
| Horizontal gridlines on white | `#CCCCCC` on `#FFFFFF` | 1.61:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

- **Colour is not the only way:** Every bar displays its exact percentage directly above the bar, and categories maintain a fixed left-to-right pairing (`Conceded` left, `Scored` right) in every interval.
- **No red against green:** Pairs deep navy blue (`#00529F`) against crimson red (`#EE324E`).
- **Simulation results:**

| Kind of colour-blindness | Scored (`#00529F`) | Conceded (`#EE324E`) | Scored on white | Conceded on white | Still distinguishable? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Protanopia (no red cones) | `#2459A2` | `#6B654E` | 6.94:1 | 5.84:1 | yes: blue against dark olive-grey |
| Deuteranopia (no green cones) | `#004C9E` | `#9A8D48` | 8.31:1 | 3.35:1 | yes: deep blue against warm ochre |
| Tritanopia (no blue cones) | `#006571` | `#FF003F` | 6.77:1 | 3.94:1 | yes: dark teal against bright crimson |

### 4. Alternative text

- **Short description:** Grouped bar chart comparing the percentage share of Real Madrid's goals scored versus conceded across seven 15-minute match intervals in the 2015–18 UEFA Champions League. Details below.
- **Long description:** Grouped bar chart of Real Madrid's 97 goals scored (navy blue) and 40 goals conceded (crimson red) across seven chronological match intervals (`1–15` to `91–120` minutes) in the 2015–16 to 2017–18 UEFA Champions League. Conceding is concentrated in the first half, peaking at 25.0% (10 goals) in `16–30` minutes. Scoring builds steadily across the match and peaks in `76–90` minutes at 22.68% (22 goals).

### 5. What I changed after the check

- **No changes required:** Both `#00529F` (`7.76:1`) and `#EE324E` (`4.04:1`) passed the `3.0:1` graphical contrast standard on white, and direct data labels ensure full readability without relying solely on color.

---

## Chart 3 · Knockout pressure shifted Real Madrid’s scoring peak to 76–90 (26.7%), vs. earlier peaks in the Group Stage (Q3)

### 1. The chart

Before the check: [tests/q3_before_plotly.html](../tests/q3_before_plotly.html) (used `#8FAADC` for Group Stage).  
After the fix: [chart-data/q3_plotly.html](../chart-data/q3_plotly.html).

### 2. Contrast

| Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
| :--- | :--- | :--- | :--- | :--- |
| Title, axis labels, and bar percentage labels (text) on white | `#2A3F5F` / `#111111` on `#FFFFFF` | 18.88:1 | 4.5:1 for text | passes |
| Group Stage bars on white *(before fix)* | `#8FAADC` on `#FFFFFF` | **2.35:1** | 3:1 for parts you need | **does not pass** |
| Group Stage bars on white *(after fix)* | `#4A6FA5` on `#FFFFFF` | 5.11:1 | 3:1 for parts you need | passes |
| Knockout Rounds bars on white | `#00529F` on `#FFFFFF` | 7.76:1 | 3:1 for parts you need | passes |
| Horizontal gridlines on white | `#EBF0F8` on `#FFFFFF` | 1.15:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

- **Colour is not the only way:** Every bar has an external percentage label (`textposition="outside"`), consistent left-to-right positioning (`Group Stage` left, `Knockout Rounds` right), and unified hover tooltips displaying phase, share, and goal counts.
- **No red against green:** Uses two distinct lightness levels of blue (`#4A6FA5` at `5.11:1` vs. `#00529F` at `7.76:1`).
- **Simulation results:**

| Kind of colour-blindness | Group Stage (`#4A6FA5`) | Knockout Rounds (`#00529F`) | Group on white | Knockout on white | Still distinguishable? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Protanopia (no red cones) | `#5973A7` | `#2459A2` | 4.73:1 | 6.94:1 | yes: medium steel blue vs. dark navy |
| Deuteranopia (no green cones) | `#4E6AA4` | `#004C9E` | 5.35:1 | 8.31:1 | yes: medium blue vs. deep navy |
| Tritanopia (no blue cones) | `#137B82` | `#006571` | 5.02:1 | 6.77:1 | yes: medium teal vs. dark teal |

### 4. Alternative text

- **Short description:** Grouped bar chart comparing Real Madrid's goal-scoring timing between the Group Stage and Knockout Rounds across seven match intervals (2015–18 UCL). Details below.
- **Long description:** Grouped bar chart comparing the percentage distribution of Real Madrid's scored goals in the Group Stage (medium blue) versus Knockout Rounds (dark navy blue) across seven match intervals (`1–15` to `91–120` minutes). In the Group Stage, scoring peaks equally in `16–30` and `46–60` minutes at 21.1% (11 goals each). In the Knockout Rounds, scoring shifts late, peaking in `76–90` minutes at 26.7% (12 goals), followed by `46–60` minutes at 22.2% (10 goals).

### 5. What I changed after the check

- **Group Stage bar colour (fixed):** `#8FAADC` failed WCAG contrast against white (`2.35:1 < 3.0:1`). Darkened it to `#4A6FA5`, increasing contrast to `5.11:1` while preserving clear lightness separation from the `7.76:1` Knockout bars.

---

## Chart 4 · Tactical waves: Defenders peaked before halftime (31–45’), Midfielders in 46–75’, and Forwards dominated 76–90’ and extra time

### 1. The chart

Before the check: [tests/q4_before_plotly.html](../tests/q4_before_plotly.html) (used `#E69F00` for Midfielders and identical circle markers for all three series).  
After the fix: [chart-data/q4_plotly.html](../chart-data/q4_plotly.html).

### 2. Contrast

| Pair (each part against the colour next to it) | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---:|---|---|
| Title and axis labels (text) on white | `#2A3F5F` / `#111111` on `#FFFFFF` | 18.88:1 | 4.5:1 for text | passes |
| Forward line & markers on white | `#0072B2` on `#FFFFFF` | 5.19:1 | 3:1 for parts you need | passes |
| Midfielder line & markers on white *(before fix)* | `#E69F00` on `#FFFFFF` | **2.25:1** | 3:1 for parts you need | **does not pass** |
| Midfielder line & markers on white *(after fix)* | `#A56900` on `#FFFFFF` | 4.54:1 | 3:1 for parts you need | passes |
| Defender line & markers on white | `#6C757D` on `#FFFFFF` | 4.69:1 | 3:1 for parts you need | passes |
| Marker white outline separating points from lines | `#FFFFFF` ring (`1.5 px`) | — | prevents overlap blur | passes |
| Horizontal gridlines on white | `#EBF0F8` on `#FFFFFF` | 1.15:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

- **Colour is not the only way:** Each playing position uses a distinct marker geometry (`symbol="position_group"`—circles for Forwards, squares for Midfielders, diamonds for Defenders) with a `1.5 px` white outline, so the three trajectories remain distinguishable even in monochrome.
- **No red against green:** Combines Okabe-Ito Blue (`#0072B2`), Dark Amber (`#A56900`), and Slate Grey (`#6C757D`).
- **Simulation results:**

| Kind of colour-blindness | Forward (`#0072B2`) | Midfielder (`#A56900`) | Defender (`#6C757D`) | Contrast on white | Still distinguishable? |
|---|---|---|---|---|---|
| Protanopia (no red cones) | `#5375B5` (4.59:1) | `#7D6D00` (5.17:1) | `#72757D` (4.61:1) | All ≥ 4.59:1 | yes: blue vs. olive vs. grey + distinct shapes |
| Deuteranopia (no green cones) | `#3B67B1` (5.58:1) | `#8B7C05` (4.21:1) | `#70737D` (4.73:1) | All ≥ 4.21:1 | yes: deep blue vs. ochre vs. grey + distinct shapes |
| Tritanopia (no blue cones) | `#008289` (4.61:1) | `#B55A59` (4.59:1) | `#687777` (4.67:1) | All ≥ 4.59:1 | yes: teal vs. dusty rose vs. slate + distinct shapes |

### 4. Alternative text

- **Short description:** Multi-series line chart showing the share of goals scored across seven match intervals by Forwards, Midfielders, and Defenders (2015–18 UCL). Details below.
- **Long description:** Multi-series line chart with distinct marker shapes showing when Forwards (blue circles, n=73), Midfielders (amber squares, n=10), and Defenders (grey diamonds, n=11) scored Real Madrid's 94 non-own goals across seven match intervals (`1–15` to `91–120` minutes). Forwards lead the opening 30 minutes at 12.33% (`1–15`, 9 goals) and 15.07% (`16–30`, 11 goals). Defenders spike before halftime in `31–45` minutes at 27.27% (3 goals). Midfielders control the early-to-mid second half, scoring 30.0% in `46–60` (3 goals) and 30.0% in `61–75` (3 goals). Forwards dominate the closing `76–90` interval at 26.03% (19 goals) and account for 100% of extra-time goals in `91–120` (3 goals).

### 5. What I changed after the check

- **Midfielder line & marker colour (fixed):** `#E69F00` failed WCAG contrast on white (`2.25:1 < 3.0:1`). Replaced it with Dark Amber `#A56900`, raising contrast to `4.54:1`.
- **Distinct marker shapes & white outlines (added):** Added `symbol="position_group"` (circles, squares, diamonds) and a `1.5 px` white marker ring so overlapping lines and points remain readable without relying on color alone.

---

**Use of AI in this accessibility check:** I used an AI assistant to help write the Python WCAG contrast and color-blindness simulation script and to draft the initial short and long alternative text descriptions (Allowed/Encouraged, Visualize phase). I ran the contrast calculations myself in Python and verified every contrast ratio, simulated hex code, and goal figure against my validated EDA tables.