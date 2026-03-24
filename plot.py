import random
import matplotlib.pyplot as plt
import numpy as np

from kelly import bet_size

# MODEL PROBABILITIES

probabilities = {
    "RCB": 0.266,
    "KKR": 0.136,
    "MI": 0.120
}

# Market odds 
market_odds = {
    "RCB": 5.0,
    "KKR": 7.0,
    "MI": 6.5
}

START_BANKROLL = 10000
SEASONS = 10000
BETS_PER_SEASON = 50   # number of betting opportunities

# SIMULATE ONE SEASON

def simulate_season():

    bankroll = START_BANKROLL

    for _ in range(BETS_PER_SEASON):

        bets = {}

        for team in probabilities:
            p = probabilities[team]
            odds = market_odds[team]

            bet = bet_size(
                bankroll, p, odds,
                mean_confidence=0.5,
                noise=0.25
            )

            bets[team] = max(bet, 0)

        total_bet = sum(bets.values())

        if total_bet > bankroll:
            scale = bankroll / total_bet
            for team in bets:
                bets[team] *= scale

       
        for team, amount in bets.items():
            bankroll -= amount

        r = random.random()
        cumulative_p = 0
        winner = None

        for team in probabilities:
            cumulative_p += probabilities[team]
            if r < cumulative_p:
                winner = team
                break

        if winner in bets:
            bankroll += bets[winner] * market_odds[winner]


    return bankroll

# MONTE CARLO SIMULATION

results = []

for _ in range(SEASONS):
    final_bankroll = simulate_season()
    results.append(final_bankroll)

results = np.array(results)


# STATISTICS

print("\nBANKROLL STATISTICS ")
print("Mean:", round(results.mean(), 2))
print("Median:", round(np.median(results), 2))
print("Probability of Loss:",
      round(np.mean(results < START_BANKROLL), 3))

log_results = np.log(results)
print("Expected Log Growth:", round(log_results.mean(), 4))
print("Geometric Growth Factor:",
      round(np.exp(log_results.mean()), 4))

#PLOT

plt.figure()

plt.hist(log_results, bins=60)

plt.title("Distribution of Log Final Bankroll")
plt.xlabel("log(Final Bankroll)")
plt.ylabel("Frequency")

plt.show()