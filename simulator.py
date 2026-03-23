import random
from collections import defaultdict
from model import win_probability, team_strength
from playoffs import simulate_playoffs  

ACTIVE_TEAMS = [
    "Mumbai Indians",
    "Chennai Super Kings",
    "Royal Challengers Bengaluru",
    "Kolkata Knight Riders",
    "Sunrisers Hyderabad",
    "Rajasthan Royals",
    "Punjab Kings",
    "Delhi Capitals",
    "Gujarat Titans",
    "Lucknow Super Giants"
]

teams = [t for t in ACTIVE_TEAMS if t in team_strength]


def simulate_match(teamA, teamB):
    p = win_probability(teamA, teamB)
    return teamA if random.random() < p else teamB


def simulate_season():
    points = {team: 0 for team in teams}

    # round robin league
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            winner = simulate_match(teams[i], teams[j])
            points[winner] += 2

    # standings
    standings = sorted(points, key=points.get, reverse=True)

    # playoffs decide champion
    champion = simulate_playoffs(standings)

    return champion


# -------- MONTE CARLO --------
def simulate_many(n=1000):
    titles = defaultdict(int)

    for _ in range(n):
        champ = simulate_season()
        titles[champ] += 1

    print("\nIPL Winning Probabilities:\n")

    for team in sorted(titles, key=titles.get, reverse=True):
        prob = titles[team] / n
        print(f"{team}: {prob:.3f}")


if __name__ == "__main__":
    simulate_many(2000)