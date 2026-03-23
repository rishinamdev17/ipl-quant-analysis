import random
from model import win_probability


def play_match(teamA, teamB):
    p = win_probability(teamA, teamB)
    return teamA if random.random() < p else teamB


def simulate_playoffs(standings):
    """
    standings = teams sorted by points (best first)
    """

    t1, t2, t3, t4 = standings[:4]

    # Qualifier 1
    q1_winner = play_match(t1, t2)
    q1_loser = t2 if q1_winner == t1 else t1

    # Eliminator
    elim_winner = play_match(t3, t4)

    # Qualifier 2
    q2_winner = play_match(q1_loser, elim_winner)

    # Final
    champion = play_match(q1_winner, q2_winner)

    return champion

