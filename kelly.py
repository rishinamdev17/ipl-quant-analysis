import random


def kelly_fraction(prob, decimal_odds,
                   mean_confidence=0.5,
                   noise=0.1):
    """
    mean_confidence : average Kelly scaling
    noise : randomness level (uncertainty)
    """

    # random confidence draw
    confidence = random.uniform(
        mean_confidence - noise,
        mean_confidence + noise
    )

    # keep inside [0,1]
    confidence = max(0, min(confidence, 1))

    b = decimal_odds - 1
    q = 1 - prob

    f = (b * prob - q) / b

    return max(f * confidence, 0)


def bet_size(bankroll, prob, odds,
             mean_confidence=0.5,
             noise=0.1):

    fraction = kelly_fraction(
        prob, odds,
        mean_confidence,
        noise
    )

    return bankroll * fraction

if __name__ == "__main__":
    print("Kelly module loaded.")

