import os
import re
import time
import requests
import pandas as pd
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "BicoccaDataMgmtUCL/1.0 (https://github.com; a.gul5@campus.unimib.it)"
}

BASE_URL = "https://" + "en.wikipedia.org" + "/wiki/"

MATCH_PAGES = [
    ("2015-16", "Group Stage", "2015–16_UEFA_Champions_League_group_stage"),
    ("2015-16", "Knockout", "2015–16_UEFA_Champions_League_knockout_phase"),
    ("2016-17", "Group Stage", "2016–17_UEFA_Champions_League_group_stage"),
    ("2016-17", "Knockout", "2016–17_UEFA_Champions_League_knockout_phase"),
    ("2017-18", "Group Stage", "2017–18_UEFA_Champions_League_group_stage"),
    ("2017-18", "Knockout", "2017–18_UEFA_Champions_League_knockout_phase"),
]

SQUAD_PAGES = [
    ("2015-16", "2015–16_Real_Madrid_CF_season"),
    ("2016-17", "2016–17_Real_Madrid_CF_season"),
    ("2017-18", "2017–18_Real_Madrid_CF_season"),
]

def normalize_stage(raw_heading, default_phase):
    if default_phase == "Group Stage":
        return "Group Stage"
    h = raw_heading.lower()
    if "round of 16" in h:
        return "Round of 16"
    if "quarter-final" in h or "quarterfinal" in h:
        return "Quarter-finals"
    if "semi-final" in h or "semifinal" in h:
        return "Semi-finals"
    if "final" in h:
        return "Final"
    return raw_heading

def extract_scorers(goal_cell):
    """Extracts scorer names and minutes from any Parsoid or legacy goal cell."""
    if not goal_cell:
        return []
    scorers = []
    items = goal_cell.find_all("li")
    if items:
        raw_lines = [li.get_text(" ", strip=True) for li in items]
    else:
        for br in goal_cell.find_all("br"):
            br.replace_with("\n")
        raw_lines = [line.strip() for line in goal_cell.get_text("\n").split("\n") if line.strip()]

    for text in raw_lines:
        if text.lower() in {"report", "penalties"}:
            continue
        parts = re.split(r"(?=(?<![\d+])\b\d{1,3}(?:\+\d+)?['′])", text)
        current_player = None
        for part in parts:
            part = part.strip(" ,;•")
            if not part:
                continue
            if not re.match(r"^\d{1,3}", part):
                clean_name = re.sub(r"\(.*?\)", "", part).strip()
                if clean_name and clean_name.lower() not in {"report", "penalties"}:
                    current_player = clean_name
            elif current_player:
                minute_match = re.search(r"(\d{1,3}(?:\+\d+)?)", part)
                minute = minute_match.group(1) if minute_match else None
                scorers.append({
                    "player_name": current_player,
                    "minute": minute,
                    "is_penalty": "pen." in part.lower(),
                    "is_own_goal": "o.g." in part.lower()
                })
    return scorers

def scrape_ucl_matches_and_goals():
    all_matches = []
    all_goals = []
    seen_matches = set()
    match_counter = 1

    for season, default_phase, page_title in MATCH_PAGES:
        url = BASE_URL + page_title
        print(f"Fetching {season} ({default_phase}) -> {url}")
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        boxes = soup.find_all("div", class_="footballbox")
        print(f"  Found {len(boxes)} footballbox matches")

        for box in boxes:
            raw_heading = default_phase

            if default_phase == "Knockout":
                for heading in box.find_all_previous(["h2", "h3", "h4"]):
                    heading_text = heading.get_text(" ", strip=True).replace("[edit]", "").strip()

                    if any(term in heading_text.lower() for term in [
                        "round of 16", "quarter-final", "quarterfinal",
                        "semi-final", "semifinal", "final"
                    ]):
                        raw_heading = heading_text
                        break
            else:
                heading = box.find_previous(["h2", "h3", "h4"])
                if heading:
                    raw_heading = heading.get_text(" ", strip=True).replace("[edit]", "").strip()

            stage = normalize_stage(raw_heading, default_phase)

            date_div = box.find("div", class_="fdate")
            date_str = date_div.get_text(" ", strip=True) if date_div else None

            home_th = box.find("th", class_="fhome")
            away_th = box.find("th", class_="faway")
            score_th = box.find("th", class_="fscore")
            if not (home_th and away_th and score_th):
                continue

            home_team = home_th.get_text(" ", strip=True)
            away_team = away_th.get_text(" ", strip=True)
            score_str = score_th.get_text(" ", strip=True)

            dedup_key = (season, date_str, home_team, away_team)
            if dedup_key in seen_matches:
                continue
            seen_matches.add(dedup_key)

            right_div = box.find("div", class_="fright")
            stadium, attendance = None, None
            if right_div:
                lines = [line.strip() for line in right_div.get_text("\n").split("\n") if line.strip()]
                if lines:
                    stadium = lines[0]
                for line in lines:
                    if "Attendance:" in line:
                        attendance = line.replace("Attendance:", "").strip()

            match_id = f"UCL_{season}_{match_counter:03d}"
            match_counter += 1

            all_matches.append({
                "match_id": match_id,
                "season": season,
                "stage": stage,
                "match_date": date_str,
                "home_team": home_team,
                "away_team": away_team,
                "score_raw": score_str,
                "stadium_raw": stadium,
                "attendance_raw": attendance,
                "source_url": url
            })

            # Detect goal cells via Soccerball_shade.svg / Soccerball-red_with_shade.svg icons
            for td in box.find_all(["td", "th"]):
                imgs = td.find_all("img", src=re.compile(r"Soccerball(?:_shade|-red)", re.I))
                if not imgs:
                    continue
                box_text = box.get_text(" ", strip=True)
                cell_text = td.get_text(" ", strip=True)
                report_idx = box_text.find("Report")
                cell_idx = box_text.find(cell_text)
                side = "home" if (report_idx == -1 or cell_idx < report_idx) else "away"
                scoring_team = home_team if side == "home" else away_team

                for g in extract_scorers(td):
                    all_goals.append({
                        "match_id": match_id,
                        "season": season,
                        "scoring_team": scoring_team,
                        "team_side": side,
                        **g
                    })

        time.sleep(1)

    os.makedirs("data/raw", exist_ok=True)
    df_matches = pd.DataFrame(all_matches)
    df_goals = pd.DataFrame(all_goals)
    df_matches.to_csv("data/raw/ucl_matches_raw.csv", index=False)
    df_goals.to_csv("data/raw/ucl_goals_raw.csv", index=False)
    print(f"Saved {len(df_matches)} total matches and {len(df_goals)} goals.")

def scrape_real_madrid_squads():
    """Scrapes Real Madrid 'Squad statistics' table (Apps & Goals in UCL) from Wikipedia."""
    squad_rows = []
    for season, page_title in SQUAD_PAGES:
        url = BASE_URL + page_title
        print(f"Fetching Real Madrid squad stats {season} -> {url}")
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        heading = soup.find(lambda tag: tag.name in ["h2", "h3", "h4"] and "squad statistics" in tag.get_text().lower())
        table = heading.find_next("table", class_="wikitable") if heading else None

        if table:
            for tr in table.find_all("tr"):
                cells = [td.get_text(" ", strip=True) for td in tr.find_all(["td", "th"])]
                if len(cells) >= 8 and cells[0].isdigit() and cells[1] in {"GK", "DF", "MF", "FW"}:
                    squad_rows.append({
                        "season": season,
                        "squad_number": cells[0],
                        "position_raw": cells[1],
                        "player_name": re.sub(r"\[.*?\]", "", cells[3]).strip(),
                        "raw_row_cells": " | ".join(cells)
                    })
        time.sleep(1)

    df_squad = pd.DataFrame(squad_rows)
    df_squad.to_csv("data/raw/rm_squad_raw.csv", index=False)
    print(f"Saved {len(df_squad)} Real Madrid squad season records to data/raw/rm_squad_raw.csv.")

if __name__ == "__main__":
    scrape_ucl_matches_and_goals()
    scrape_real_madrid_squads()
