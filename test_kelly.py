from kelly import bet_size

bankroll = 10000

probabilities = {
    "RCB": 0.266,
    "KKR": 0.136,
    "MI": 0.120
}

market_odds = {
    "RCB": 5.0,
    "KKR": 7.0,
    "MI": 6.5
}

print("\n===== IPL BETTING DECISIONS =====\n")

for team in probabilities:

    model_p = probabilities[team]
    odds = market_odds[team]

    market_p = 1 / odds
    edge = model_p - market_p

    bet = bet_size(bankroll, model_p, odds)
    fraction = bet / bankroll

    decision = "BET" if bet > 0 else "SKIP"
    ev = model_p * (odds - 1) - (1 - model_p)

    print(
        f"{team:4} | "
        f"Model P: {model_p:.3f} | "
        f"Market P: {market_p:.3f} | "
        f"Edge: {edge:+.3f} | "
        f"Bet %: {fraction*100:.2f}% | "
        f"EV: {ev:+.3f} | "
        f"{decision}"
    )