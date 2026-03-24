
from collections import defaultdict
from build_matches import get_matches

matches = get_matches()

# ELO SETTINGS 
K = 20         
START_RATING = 1500

ratings = defaultdict(lambda: START_RATING)


def expected_score(rA, rB):
    """Probability A beats B"""
    return 1 / (1 + 10 ** ((rB - rA) / 400))


# TRAIN ELO 
for m in matches:
    teamA = m["team1"]
    teamB = m["team2"]
    winner = m["winner"]

    rA = ratings[teamA]
    rB = ratings[teamB]

    pA = expected_score(rA, rB)
    pB = 1 - pA

    if winner == teamA:
        sA, sB = 1, 0
    elif winner == teamB:
        sA, sB = 0, 1
    else:
        continue

    ratings[teamA] += K * (sA - pA)
    ratings[teamB] += K * (sB - pB)


team_strength = dict(ratings)


def win_probability(teamA, teamB):
    rA = team_strength.get(teamA, START_RATING)
    rB = team_strength.get(teamB, START_RATING)
    return expected_score(rA, rB)


if __name__ == "__main__":
    print("Sample Ratings:")
    for t in list(team_strength)[:10]:
        print(t, round(team_strength[t], 1))