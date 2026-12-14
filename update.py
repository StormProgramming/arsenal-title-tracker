"""Fetch Arsenal's Premier League results from football-data.org into data.json."""
import json, os, urllib.request

ARSENAL = 57
URL = "https://api.football-data.org/v4/competitions/PL/matches?season=2026"
SHORT = {"Nottingham": "Nottm Forest", "Brighton Hove": "Brighton", "Tottenham": "Spurs", "Leeds United": "Leeds"}


def build(matches):
    mine = sorted((m for m in matches if ARSENAL in (m["homeTeam"]["id"], m["awayTeam"]["id"])),
                  key=lambda m: m["utcDate"])
    played, upcoming = [], None
    for m in mine:
        home = m["homeTeam"]["id"] == ARSENAL
        other = m["awayTeam" if home else "homeTeam"]
        name = other.get("shortName") or other["name"]
        row = {"opp": SHORT.get(name, name), "venue": "H" if home else "A"}
        if m["status"] in ("FINISHED", "AWARDED"):
            ft = m["score"]["fullTime"]
            us, them = (ft["home"], ft["away"]) if home else (ft["away"], ft["home"])
            row.update(score=f"{us}-{them}", pts=3 if us > them else 1 if us == them else 0)
            played.append(row)
        elif upcoming is None and m["status"] in ("SCHEDULED", "TIMED", "IN_PLAY", "PAUSED"):
            upcoming = {**row, "date": m["utcDate"]}
    return {"played": played, "next": upcoming}


def main():
    req = urllib.request.Request(URL, headers={"X-Auth-Token": os.environ["FOOTBALL_DATA_TOKEN"]})
    with urllib.request.urlopen(req, timeout=30) as res:
        new = build(json.load(res)["matches"])
    with open("data.json") as f:
        old = json.load(f)
    # Never replace good data with a shorter or empty response.
    if len(new["played"]) < len(old["played"]):
        raise SystemExit(f"Feed has {len(new['played'])} results, we have {len(old['played'])}. Keeping old data.")
    with open("data.json", "w") as f:
        json.dump(new, f, indent=1)


if __name__ == "__main__":
    main()
