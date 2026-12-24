# Sources and Licences

## 1. Wikipedia – UEFA Champions League and Real Madrid Season Articles

**Publisher:** Wikimedia Foundation  
**Content contributors:** Wikipedia contributors  
**Website:** English Wikipedia  
**Data collection method:** Web scraping using Python (`requests` and `BeautifulSoup4`).

### Exact Source URLs

The following nine English Wikipedia articles were used to collect match results, goal information and Real Madrid squad statistics for the three UEFA Champions League seasons.

**2015–16 Season**
- [UEFA Champions League Group Stage](https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_group_stage)
- [UEFA Champions League Knockout Phase](https://en.wikipedia.org/wiki/2015%E2%80%9316_UEFA_Champions_League_knockout_phase)
- [Real Madrid CF Season](https://en.wikipedia.org/wiki/2015%E2%80%9316_Real_Madrid_CF_season)

**2016–17 Season**
- [UEFA Champions League Group Stage](https://en.wikipedia.org/wiki/2016%E2%80%9317_UEFA_Champions_League_group_stage)
- [UEFA Champions League Knockout Phase](https://en.wikipedia.org/wiki/2016%E2%80%9317_UEFA_Champions_League_knockout_phase)
- [Real Madrid CF Season](https://en.wikipedia.org/wiki/2016%E2%80%9317_Real_Madrid_CF_season)

**2017–18 Season**
- [UEFA Champions League Group Stage](https://en.wikipedia.org/wiki/2017%E2%80%9318_UEFA_Champions_League_group_stage)
- [UEFA Champions League Knockout Phase](https://en.wikipedia.org/wiki/2017%E2%80%9318_UEFA_Champions_League_knockout_phase)
- [Real Madrid CF Season](https://en.wikipedia.org/wiki/2017%E2%80%9318_Real_Madrid_CF_season)

### Data Collected

The articles were used to extract:

- Match dates, participating teams, scores, stadiums and attendance where available.
- Goal scorers, scoring minutes, penalties and own-goal indicators.
- Real Madrid squad statistics, including player names, squad numbers and playing positions.

### Licence

Wikipedia text is generally available under the **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** licence, subject to applicable exceptions and third-party material.

**Licence information:**
- [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [Full Legal Code](https://creativecommons.org/licenses/by-sa/4.0/legalcode)

### Terms of Use and Reuse Policy

The following Wikimedia policies were consulted:

- [Wikimedia Foundation – Terms of Use](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)
- [Reusing Wikipedia Content](https://en.wikipedia.org/wiki/Wikipedia:Reusing_Wikipedia_content)

Reuse is subject to applicable licensing conditions, including attribution and ShareAlike requirements where relevant. Third-party material may be subject to separate licences or restrictions.

### Attribution and Modifications

The original source URLs are retained in the `source_url` column of `ucl_matches_raw.csv` to support source traceability.

The collected information was subsequently processed and transformed for the project's research questions. The raw extracted data and subsequent transformations are documented in the project repository.

The project's own code, analysis and visualisations are documented separately under the repository's `LICENSE.md`. This project licence does not replace or override the licences applicable to reused source material.

---

## 2. Data Collection and Responsible Access

The data was collected using Python libraries:

- `requests` – to retrieve Wikipedia article pages.
- `BeautifulSoup4` – to parse HTML and extract relevant information.

A descriptive User-Agent header was included in the requests, and a one-second delay was introduced between article requests as a responsible access practice.

**Note:** These technical practices support transparent and considerate data collection; they do not themselves grant reuse permissions. Reuse remains subject to the applicable source licences and terms.