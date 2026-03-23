import csv

TEAM_MAP = {
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Kings XI Punjab": "Punjab Kings",
    "Delhi Daredevils": "Delhi Capitals",
    "Rising Pune Supergiants": "Rising Pune Supergiant"
}
def normalize(team):
    return TEAM_MAP.get(team, team)

matches = {}

with open("IPL.csv", newline='', encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        match_id = row["match_id"]

        if match_id not in matches:
            matches[match_id] = {
                "team1": normalize(row["batting_team"]),
                "team2": normalize(row["bowling_team"]),
                "winner": normalize(row["match_won_by"]),
                "season": row["season"]
            }

match_list = list(matches.values())


def get_matches():
    return match_list


if __name__ == "__main__":
    print("Total matches:", len(match_list))
    print(match_list[:5])