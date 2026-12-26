# Exercise 4 · Quality assessment and cleaning of your data

**Primary research question (Q1):** How did goal-scoring timing and playing positions characterize Real Madrid's goals scored and conceded across the 2015–16 to 2017–18 UEFA Champions League campaigns?  
**Secondary research questions (Q2–Q4):**
- **Q2:** In which 15-minute match intervals, including stoppage time, did Real Madrid score and concede the highest shares of goals?
- **Q3:** How did Real Madrid's goal-scoring timing differ between the Group Stage and the Knockout Rounds?
- **Q4:** How did goal-scoring timing differ across forwards, midfielders, and defenders?

**My data:** Three raw CSV tables acquired from English Wikipedia via Python (`requests` and `BeautifulSoup`):
- `ucl_matches_raw.csv`: 375 UEFA Champions League matches across 2015–16, 2016–17, and 2017–18 (10 columns).
- `ucl_goals_raw.csv`: 1,128 goal events across those three tournaments (8 columns).
- `rm_squad_raw.csv`: 83 Real Madrid squad season records across the three campaigns (5 columns).

---

## 1. Cleaning plan (before changing anything)

**What I looked at.** I opened the three raw files without modifying them, verified their UTF-8 encoding, inspected column data types and value formats, and checked structural consistency against the 8-point cleaning checklist. The structure is valid across all three files (one row per observation, one column per variable), and `ucl_matches_raw.csv` and `ucl_goals_raw.csv` contain no unexpected missing values once penalty shootout kicks are excluded.

| Problem | Task (checklist item) | Priority |
| :--- | :--- | :--- |
| Raw match and goal files cover all tournament teams (375 matches, 1,128 goals) rather than Real Madrid's 39 matches | Scope filtering *(Pre-step)* | 1 |
| In `ucl_matches_raw.csv`, `match_date`, `season`, `attendance_raw`, and `score_raw` are stored as general/text type; in `ucl_goals_raw.csv` and `rm_squad_raw.csv`, variables are stored as general/text type | 2 · Type and format | 2 |
| In `ucl_matches_raw.csv`, `match_date` contains dual formats (`"15 September 2015 ( 2015-09-15 )"`) and `score_raw` includes suffixes like `(a.e.t.)`; in `ucl_goals_raw.csv`, `minute` combines base and stoppage time (`"45+2"`) | 3 · Conventions & 5 · Multiple values | 3 |
| In `ucl_goals_raw.csv`, scorer names use abbreviated match-box forms (e.g., `"Ronaldo"`) compared to full names in `rm_squad_raw.csv` (`"Cristiano Ronaldo"`), and accented characters require explicit `utf-8-sig` export for spreadsheet compatibility | 6 · Spelling & 7 · Disambiguation | 4 |
| Final verification across cleaned tables to confirm zero duplicate rows remain | 8 · Duplicates | Last |

---

## 2. Cleaning log (one line for each step)

The original raw files (`v1`) remain untouched in `raw-data/`. Intermediate and final cleaned versions (`v2` to `v4`) are saved in `clean-data/` with `utf-8-sig` encoding.

| Step | What changed | Rows or cells affected | File version (before → after) |
| :--- | :--- | :--- | :--- |
| 1 | **Scope filtering:** Filtered matches to Real Madrid (`home_team` or `away_team == "Real Madrid"`) and filtered goals using those 39 `match_id`s; verified `0` null minutes | Matches: 336 rows out (375 → 39)<br>Goals: 991 rows out (1,128 → 137) | `v1 → v2` |
| 2 | **Type & conventions (`rm_matches`):** Extracted ISO `match_date` (`YYYY-MM-DD`), stripped commas in `attendance_raw` (`int`), extracted integer `home_goals` and `away_goals` from `score_raw`, and created `phase` (`Group Stage` vs. `Knockout`) | 4 columns parsed + 1 column added across 39 rows | `v2 → v3` |
| 3 | **Type, conventions & cross-check (`rm_goals`):** Created `goal_type` (`Scored` vs. `Conceded`), split `minute` into integer `base_minute` and `added_minute`, and cross-checked match-by-match goal totals against `rm_matches` (`0` discrepancies across 39 matches) | 3 columns added across 137 rows | `v2 → v3` |
| 4 | **Time intervals, name standardization & position mapping:** Binned `base_minute` into 7 ordered intervals (`1–15` to `91–120`); standardized abbreviated scorer names via `NAME_MAP` (`[N]` cells updated) and merged `(season, player_name_clean)` with `rm_squad_raw.csv` to assign `position_group` (`Forward`, `Midfielder`, `Defender`, `Own Goal`, `Opponent`); verified `0` missing positions and `0` duplicates | `[N]` name cells standardized; 2 analytical columns added across 137 rows; 0 duplicate rows removed | `v3 → v4` |

---

## 3. Before and after

Files in my repository:
- Raw originals (untouched): `raw-data/ucl_matches_raw.csv`, `raw-data/ucl_goals_raw.csv`, `raw-data/rm_squad_raw.csv`
- Intermediate versions: `clean-data/rm_matches_v2.csv`, `clean-data/rm_goals_v2.csv`, `clean-data/rm_matches_v3.csv`, `clean-data/rm_goals_v3.csv`
- Final cleaned datasets: `clean-data/rm_matches_v4.csv`, `clean-data/rm_goals_v4.csv`

| Metric | Before (`v1` raw) | After (`v4` clean) |
| :--- | :--- | :--- |
| Match rows (`rm_matches`) | 375 (all UCL teams) | 39 (Real Madrid only) |
| Goal rows (`rm_goals`) | 1,128 (all UCL teams) | 137 (`[N_scored]` Scored, `[N_conceded]` Conceded) |
| Match score discrepancies (`rm_matches` vs. `rm_goals`) | Unverified | 0 across 39 matches |
| Missing `position_group` values (Real Madrid scorers) | Unmapped | 0 |
| Duplicate rows (`rm_matches` / `rm_goals`) | Unverified | 0 / 0 |

Before cleaning, match dates and scores were stored as unparsed text strings, goal minutes combined stoppage time (`45+2`) as text, and scorer names in goal logs did not match full squad names, preventing automated grouping by time interval or playing position. After cleaning, all 39 matches and 137 goals reconcile exactly, every goal is assigned to a chronological 15-minute interval, and every Real Madrid goal is mapped to a verified playing position or `Own Goal`.

---

## 4. Limits of your data

- **Opponent playing positions are not available:** `rm_squad_raw.csv` covers Real Madrid's squad registrations only. Consequently, playing position analysis (`Q1` and `Q4`) applies exclusively to goals scored by Real Madrid, while goals conceded are labeled `"Opponent"` and analyzed by match timing (`Q2`).
- **Stoppage time bundled into final 15-minute intervals:** Following football analytics convention, first-half stoppage time (`45+`) is grouped into `31–45` and second-half stoppage time (`90+`) into `76–90`, making those two intervals slightly longer than 15 minutes of play.
- **Extra time (`91–120`) occurs in only two knockout matches:** Only the 2015–16 Final (vs. Atlético Madrid) and the 2016–17 Quarter-final 2nd leg (vs. Bayern Munich) went to extra time, creating a smaller sample size in the `91–120` bin.
- **Unequal match counts between stages (`Q3`):** Real Madrid played 18 Group Stage matches (6 per season) versus 21 Knockout matches (7 per season), so stage comparisons require relative shares (percentages) or goals per match rather than raw counts alone.
- **Season-level primary positions:** Playing positions reflect each player's official seasonal squad classification (`FW`, `MF`, `DF`) on Wikipedia rather than match-by-match tactical formations.
