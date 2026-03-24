**IPL Quantitative Analysis & Betting Engine**

A quantitative modeling and decision-making system that estimates Indian Premier League (IPL) championship probabilities and derives optimal betting allocations using probabilistic simulation and Kelly Criterion portfolio sizing.

This project treats sports outcomes as a stochastic financial market, transforming historical match data into a complete quantitative decision pipeline similar to workflows used in quantitative trading.

The project converts raw historical IPL data into betting decisions through the following pipeline:

Historical Match Data
        ↓
ELO Rating Model
        ↓
Match Win Probabilities
        ↓
Season + Playoff Simulation
        ↓
Monte Carlo Tournament Engine
        ↓
Championship Probabilities
        ↓
Market Odds Comparison
        ↓
Kelly Optimal Bet Sizing
        ↓
Bankroll Growth Simulation
________________________________________________________________

**Core Components**

1. Data Processing (build_matches.py)
	•	Parses ball-by-ball IPL dataset (2008–2025)
	•	Extracts unique match outcomes
	•	Normalizes franchise name changes across seasons
	•	Produces structured match history for modeling

Key challenge solved:
	•	Team renaming inconsistencies (Delhi Daredevils → Delhi Capitals, etc.)

2. Probabilistic Rating Model (model.py)

An ELO rating system is trained sequentially across historical matches.

Each match updates beliefs about team strength:
New Rating = Old Rating + K × (Actual − Expected)
Where expected outcome is:
        P(A beats B) = 1 / (1 + 10^((RB − RA)/400))

3. Season Simulator (simulator.py)

Models an IPL season as:
	•	Round-robin league phase
	•	Points table construction
	•	Official IPL playoff format:
	•	Qualifier 1
	•	Eliminator
	•	Qualifier 2
	•	Final

Match outcomes are sampled probabilistically using model probabilities.

4. Monte Carlo Engine..

Thousands of simulated seasons estimate championship likelihood:
Repeat N times:
    simulate entire season
    record champion
Output example:
Royal Challengers Bengaluru: 0.266
Kolkata Knight Riders:       0.136
Mumbai Indians:              0.120

Interpretation:- Estimated probability distribution over IPL winners.

5. Kelly Criterion Betting Engine (kelly.py)

Transforms probability forecasts into optimal capital allocation.

Kelly fraction: f* = (bp − q) / b
where:
	•	p = model probability
	•	b = odds − 1
	•	q = 1 − p

Enhancements implemented:
	•	Fractional Kelly scaling
	•	Randomized confidence factor
	•	Uncertainty-aware bet sizing

This mimics real trading systems where model confidence varies over time.

6. Betting Decision System (test_kelly.py)

For each team:
	•	compares model probability vs market implied probability
	•	computes edge
	•	calculates expected value (EV)
	•	outputs actionable decision

RCB | Model P: 0.266 | Market P: 0.200 | Edge: +0.066 | Bet %: 4.07% | BET

7. Bankroll Simulation & Risk Analysis (plot.py)

Simulates thousands of betting seasons to analyze wealth dynamics.

Metrics computed:
	•	Mean final bankroll
	•	Median bankroll
	•	Probability of loss
	•	Expected log growth
	•	Geometric growth factor

Example results-
Mean Wealth:          19,537
Median Wealth:        15,604
Probability of Loss:  23.2%

**Insight:**
Kelly maximizes long-run growth but introduces volatility, a core concept in quantitative finance.
The project generates bankroll distribution plots showing outcome dispersion across simulated betting careers.

This highlights:
•	asymmetric payoff distributions
•	tail risk
•	long-term growth dynamics
## Challenges & Model Corrections

### Fixing a Kelly Simulation Flaw " Mutually Exclusive Outcomes"

During development, an important logical flaw was identified in the betting simulation.

The early implementation evaluated Kelly bet sizes sequentially for each team within a single betting opportunity. After computing a bet for one team, the bankroll was immediately updated before evaluating the next team.

This introduced two problems:

1. Sequential bankroll distortion — later bets were calculated using a reduced bankroll, which does not represent simultaneous market betting.
2. Non-exclusive outcomes — each team’s result was simulated independently, allowing multiple teams to "win" within the same opportunity, which is impossible in real sports markets.

This created probability leakage and biased growth estimates.


### Correction Implemented

The simulation was redesigned to model markets correctly:

- All Kelly bet sizes are computed first using the same starting bankroll.
- Total exposure is deducted simultaneously.
- A single winner is sampled using a categorical distribution over model probabilities.
- Only the winning position receives a payout.
- Total exposure is capped at 1.0 (full Kelly) or a user-defined fraction to prevent    over-leverage during simultaneous betting.

This enforces mutually exclusive outcomes, matching real betting and financial market settlement mechanics.


### Quant Insight-
Detecting and correcting this issue highlighted an important principle:

> Correct stochastic structure matters more than complex modeling.

Even mathematically sound strategies like Kelly sizing can produce misleading results if event dependencies are modeled incorrectly.

This correction significantly improved realism in bankroll dynamics and risk estimation.

**Project Structure**
ipl-quant-analysis/
│
├── build_matches.py
├── model.py
├── simulator.py
├── playoffs.py
├── kelly.py
├── test_kelly.py
├── plot.py
├── IPL.csv
├── requirements.txt
└── README.md

**Design Philosophy**

This project intentionally emphasizes:
	•	simplicity of models
	•	clarity of probabilistic reasoning
	•	simulation-driven decision making

The goal is not prediction accuracy alone, but building a complete quantitative decision framework.

**Future Improvements**
•	Time-decayed ELO ratings
•	Player-level features
•	Bayesian uncertainty estimation
•	Market odds scraping
•	Reinforcement learning bet allocation

## Dataset

Due to GitHub file size limits, the IPL dataset is not included.

Download dataset from:
https://www.kaggle.com/code/arbazkhan971/indian-premier-league-analysis-2008-2025?scriptVersionId=292358310&cellId=1

Author: arbazkhan971
The dataset contains detailed ball-by-ball match information across IPL seasons.
Place `IPL.csv` inside the project root directory before running simulations.

**Author**
**RISHI NAMDEV**
Quantitative Modeling • Probability • Simulation Systems