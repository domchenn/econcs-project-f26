# When Is Tanking Worthwhile?

### Team Incentives, Nash Equilibria, and NBA Draft Lottery Reform

CSCI 3369 — Economics and Computation  
Boston College | Fall 2026

## Overview

The NBA draft lottery is designed to promote competitive balance by
providing weaker franchises with opportunities to acquire emerging talent.
However, this mechanism can create incentives for teams to sacrifice
current competitiveness in exchange for future benefits, a strategy
commonly referred to as tanking.

This project investigates the strategic and economic incentives created
by NBA draft lottery mechanisms. We combine historical draft-pick
valuations, exact probability calculations, season models, and game theory
to evaluate when tanking becomes individually rational and how changes
to lottery design affect strategic behavior.

We compare the 2019 NBA draft lottery mechanism with a modeled version
of the 2027 reform.

## Research Question

Under what conditions is tanking a rational strategy for NBA teams,
and how do changes to the draft lottery mechanism affect strategic
behavior and the league's broader objectives?

## Research Objectives

- Compute complete draft-pick probability distributions under the
  2019 and modeled 2027 lottery mechanisms.
- Estimate historical draft-pick values using NBA player performance.
- Model the trade-off between current playoff qualification and
  future draft-player production.
- Characterize best responses, dominant strategies, and Nash equilibria.
- Evaluate robustness across team strengths, preferences, tanking
  probabilities, and draft-pick valuation specifications.
- Examine Pareto efficiency and the league's competing objectives
  of competitive effort and draft assistance.

## Methodology

### Lottery Probability Calculations

The 2019 lottery probabilities are calculated through exact enumeration
of all 24,024 ordered outcomes of the first four lottery selections.

The modeled 2027 lottery probabilities are calculated using subset
dynamic programming over the sixteen lottery entrants.

Both implementations are validated against Monte Carlo simulations.

### Historical Draft-Pick Valuation

Draft-pick values are estimated using historical NBA draft cohorts
from 2000 through 2022 and cumulative player Win Shares over the
first four calendar seasons following each draft.

The final analysis considers all thirty first-round draft positions
and evaluates several valuation specifications:

- Full-sample empirical means
- Monotone isotonic valuations
- Early-era valuations (2000–2010)
- Modern-era valuations (2011–2022)
- Mean-matched valuation specifications

These alternatives allow us to examine whether the strategic results
depend on historical sample selection, overall draft value, or
relative differences between draft positions.

### Game-Theoretic Season Models

Teams choose between two preseason strategies:

- **Compete (C):** Prioritize current competitive success.
- **Tank (T):** Reduce current competitiveness to pursue greater
  expected draft rewards.

The team utility function combines current playoff qualification
probability with expected future draft-player value:

$$
U_i^M(a) =
\Pr(Q_i=1 \mid a) + \eta_i D_i^M(a)
$$

where:

- $M$ is the lottery mechanism.
- $a$ is the strategic action profile.
- $Q_i$ indicates playoff qualification.
- $D_i^M(a)$ is expected draft-player Win Shares.
- $\eta_i$ represents the relative value assigned to future
  draft-player production.

The analysis begins with an individual team's optimization problem
and extends to a simultaneous two-team season game with dependent
records arising from shared games.

### League Objectives

We distinguish individual team utility, Nash equilibrium,
Pareto efficiency, and league-level policy objectives.

The league analysis evaluates the trade-off between encouraging
competitive effort and directing draft assistance toward weaker
franchises.

## Key Findings

### Baseline Mechanism Comparison

Under full-sample historical draft valuations, a common preference
weight of 0.15, and a tanking win probability of 0.20, all twelve
selected strength-pair and conference comparisons transition from
mutual tanking under the 2019 mechanism to mutual competition under
the modeled 2027 mechanism.

Across forty-eight selected conditional comparisons involving
alternative tanking probabilities, the modeled reform reduces
draft gains from tanking and raises the corresponding preference
thresholds under baseline valuations.

### Valuation Robustness

The baseline equilibrium comparison is sensitive to the historical
draft-pick valuation specification.

| Valuation specification | Mutual tanking to mutual competition |
|-------------------------|--------------------------------------:|
| Full-sample empirical | 12/12 |
| Full-sample isotonic | 12/12 |
| Early era (2000–2010) | 12/12 |
| Modern era (2011–2022) | 1/12 |
| Modern era matched to baseline mean | 2/12 |
| Baseline matched to modern-era mean | 12/12 |

The modern-era valuations reverse the baseline mechanism comparison
for the weakest team pair in both conference settings.

Matching average draft values does not substantially restore the
baseline contrast, demonstrating the importance of relative
draft-pick valuations.

### Heterogeneous Preferences

Teams with identical competitive strengths may choose different
strategies when they assign different values to future draft
opportunities.

Consequently, team strength alone is insufficient to determine
whether tanking is individually rational.

### League-Level Trade-offs

Discouraging tanking can improve competitive effort while reducing
draft assistance to weaker franchises.

The preferred mechanism therefore depends on how the league values
competition relative to targeted rebuilding opportunities.

These findings are conditional on the modeled scenarios and
assumptions, rather than predictions of actual franchise behavior
or estimates of comprehensive NBA welfare.

## Repository Structure

| Directory | Description |
|-----------|-------------|
| `src/lottery/` | Lottery simulations and exact probability calculations |
| `src/valuation/` | Historical draft-pick valuation |
| `src/game/` | Earlier single-game strategic models |
| `src/analysis/` | Expected draft rewards and strategic incentive analysis |
| `src/season/` | Final preseason season models and mechanism comparisons |
| `src/visualization/` | Research visualization scripts |
| `config/season/` | Season-model parameters and scenario configurations |
| `data/` | Data and processed valuation inputs |
| `level1/` | Earlier season-model implementation and historical data |
| `results/` | Generated computational results |
| `figures/` | Research figures |
| `notes/` | Research methodology, findings, assumptions, and development history |
| `contributions/` | Individual contribution records |
| `scripts/` | Data preparation and research validation utilities |

The final paper primarily uses the season-model implementation in
`src/season/`. Earlier single-game and Level 1 models are retained
as part of the project's development history but use different
utility specifications.

## Installation

Clone the repository:

```bash
git clone https://github.com/domchenn/econcs-project-f26.git
cd econcs-project-f26
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies used across the project:

```bash
python3 -m pip install numpy scipy matplotlib scikit-learn
```

Run the following commands from the repository root.

## Reproducing Results

### 1. Lottery Probability Calculations

```bash
python3 src/lottery/lottery_2019.py
python3 src/lottery/lottery_2019_exact.py

python3 src/lottery/lottery_2027.py
python3 src/lottery/lottery_2027_exact.py
```

Probability matrices are stored in `results/`.

### 2. One-Team Season Analysis

```bash
python3 -m src.season.run_warriors
python3 -m src.season.run_strength_sensitivity
```

### 3. Two-Team Season Analysis

```bash
python3 -m src.season.run_two_team
python3 -m src.season.dominant_strategies
python3 -m src.season.payoff_examples
```

### 4. Lottery Mechanism Comparison

```bash
python3 -m src.season.mechanism_comparison
python3 -m src.season.mechanism_robustness
python3 -m src.season.mechanism_unequal
python3 -m src.season.mechanism_tank_sensitivity
```

### 5. Heterogeneous Preferences

```bash
python3 -m src.season.heterogeneous_preferences
python3 -m src.season.plot_heterogeneous_preferences
```

### 6. Efficiency and League Objectives

```bash
python3 -m src.season.equilibrium_efficiency
python3 -m src.season.plot_equilibrium_efficiency
python3 -m src.season.league_objectives
python3 -m src.season.league_normalization
```

### 7. Draft Valuation Robustness

```bash
python3 -m src.season.valuation_robustness
python3 -m src.season.plot_valuation_robustness
python3 -m src.season.plot_valuation_level_shape
```

The robustness analysis reuses saved season outcomes and draft-pick
probability distributions while varying the historical valuation
vectors.

### 8. Final Input and Mechanism Audit

```bash
python3 -m src.season.final_input_audit
```

This audit reconstructs historical player valuations from saved
data and examines the contribution of individual draft positions
to marginal draft rewards.

For more detailed reproduction instructions, see
[Submission Readiness and Reproduction](notes/21_submission_readiness.md).

## Computational Validation

Run the final research audit:

```bash
python3 scripts/check_final_research.py
```

Final validation output:

```text
Ran 19 tests

OK
PASS: headline counts, all30 mean matching, analytical crossings,
five final PDF assets, and season test suite.
Final LaTeX/page compliance not evaluated.
```

The audit verifies:

- Headline equilibrium comparison results
- Mean matching across thirty draft positions
- Analytical league-objective crossings
- Selected generated PDF assets
- Season-model unit tests

Additional validation includes probability normalization,
Monte Carlo comparisons, historical data reconstruction,
unilateral deviation checks, and draft-gain decomposition
identities.

These checks establish internal computational consistency under
the model assumptions. They do not establish empirical validity
or independently verify every institutional assumption.

## Research Documentation

Detailed methodology and findings are documented in the
[research notes](notes/README.md).

Key documents include:

- [Preseason Season Model](notes/06_preseason_season_model.md)
- [Two-Team Season Model](notes/08_two_team_season_model.md)
- [Lottery Mechanism Comparison](notes/11_mechanism_comparison.md)
- [Mechanism Strength Robustness](notes/12_mechanism_strength_robustness.md)
- [Tanking Probability Sensitivity](notes/14_tanking_probability_sensitivity.md)
- [Heterogeneous Preferences](notes/15_heterogeneous_preferences.md)
- [Equilibrium Efficiency and League Objectives](notes/16_equilibrium_efficiency_and_league_objectives.md)
- [Matched League Objectives](notes/17_matched_league_objectives.md)
- [Draft Valuation Robustness](notes/18_draft_valuation_robustness.md)
- [Final Research Findings](notes/19_final_paper_handoff.md)
- [Related Work](notes/20_related_work.md)
- [Submission Readiness and Reproduction](notes/21_submission_readiness.md)
- [Final Input and Mechanism Audit](notes/22_final_input_and_mechanism_audit.md)

## Selected Research Figures

- [Mechanism Comparison](figures/season/mechanism_robustness_equilibria.pdf)
- [Heterogeneous Preferences](figures/season/heterogeneous_preferences_A43_B43.pdf)
- [Equilibrium Efficiency](figures/season/equilibrium_efficiency.pdf)
- [League Normalization Sensitivity](figures/season/league_normalization_sensitivity.pdf)
- [Draft Valuation Robustness](figures/season/valuation_robustness.pdf)
- [Valuation Level and Shape](figures/season/valuation_level_shape.pdf)
- [Draft-Gain Decomposition](figures/season/valuation_gain_decomposition.pdf)

## Data Sources

Historical draft and player-performance data are obtained from
the Basketball Reference datasets maintained by Sumitro Datta.

- [Basketball Reference Datasets](https://github.com/sumitrodatta/bball-reference-datasets)
- [Basketball Reference Win Shares Methodology](https://www.basketball-reference.com/about/ws.html)

Lottery rules are informed by official NBA publications:

- [2019 Draft Lottery Reform](https://pr.nba.com/nba-draft-lottery-reform-player-rest-rules/)
- [2027 Draft Lottery Reform](https://pr.nba.com/nba-board-of-governors-approves-new-draft-lottery-system-to-address-tanking/)

Additional academic references and institutional sources are documented
in the research paper and related-work notes.

## Modeling Assumptions and Limitations

- Teams select binary preseason strategies rather than dynamically
  adjusting effort throughout the season.
- Team preferences and tanking win probabilities are illustrative
  parameters rather than empirically calibrated franchise preferences.
- Current competitive success is represented by playoff qualification.
- Background standings and simplified Play-In probabilities are
  assumed in the season models.
- The 2027 lottery is a modeled implementation of the published
  framework, including an assumed method of enforcing bottom-three
  pick protection.
- Historical draft eligibility restrictions are assumed nonbinding
  in the primary mechanism comparisons.
- Trades, free agency, revenue, and championship probabilities are
  not explicitly incorporated.
- Historical player Win Shares serve as a proxy for draft-pick value
  rather than a causal estimate of additional franchise wins.
- Historical valuation uncertainty is not propagated through the
  complete season equilibrium analysis.

The project evaluates conditional strategic incentives and mechanism
trade-offs. It does not identify actual intentional losing or
establish a universally optimal lottery policy.

## Generative AI Assistance

We directed the research, formulated the research question, selected
the modeling assumptions, and determined the methodological and
experimental direction of the study.

We used generative AI tools, including ChatGPT and Codex, extensively
to assist with computational implementation, debugging, validation,
visualization, literature exploration, interpretation of results,
and manuscript preparation.

We evaluated AI-generated suggestions, made the final research and
modeling decisions, and take responsibility for the accuracy,
interpretation, and conclusions of our work.

## Citation

Chen, D., Cho, J., and Wright, C. (2026).
*When Is Tanking Worthwhile? Team Incentives, Nash Equilibria,
and NBA Draft Lottery Reform.*

CSCI 3369: Economics and Computation. Boston College.

https://github.com/domchenn/econcs-project-f26
