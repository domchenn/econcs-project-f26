# 15. Independent Team Preferences

## Question and setup

Previous season equilibrium maps imposed eta_A=eta_B. The utility formulation did
not require that restriction. We now test independent weights for 43/43 and 35/43,
both conference settings, both mechanisms, with p_T=.20 for both teams. Each eta
varies over 0–.30 in .001 steps. Thus eight environments each have a 301x301 grid,
for 724,808 parameter cases.

We reuse the saved action-dependent playoff probabilities and draft rewards from
`results/season/mechanism_tank_sensitivity/action_outcomes.csv`. Preferences change
utilities, not physical season outcomes or lottery odds. No seasons are rerun and
no new team-strength or tanking-effect estimates are introduced.

For each profile (a_A,a_B), team i receives

    U_i = Pr(Q_i=1 | a_A,a_B) + eta_i E[d_{P_i} | a_A,a_B].

Each team's best response uses its own weight. Opponent preferences matter through
which action the opponent chooses; there is no direct eta_B term in A's payoff.
The game is complete information: each parameter point describes known preferences,
not private types or uncertainty about the opponent's priorities.

## Findings and examples

Profiles are ordered A,B; C=compete and T=tank. All examples below are same-conference.

| Strengths | eta_A | eta_B | 2019 pure Nash | Modeled 2027 pure Nash |
|---|---:|---:|---|---|
| 43/43 | .05 | .15 | CT | CC |
| 43/43 | .15 | .05 | TC | CC |
| 35/43 | .15 | .05 | TC | CC |
| 35/43 | .10 | .25 | TT | CT |

1. Equal ability does not imply equal actions. In the 43/43 .05/.15 example, C is
   strictly dominant for A and T strictly dominant for B under 2019. Their different
   priorities alone select CT. Reversing the preferences gives TC in this symmetric
   environment. Under modeled 2027, both strictly prefer C at those weights.
2. Different ability and different priorities interact. For 35/43 at .10/.25, the
   equilibrium changes from 2019 TT to modeled 2027 CT. The weaker A competes while
   stronger B tanks, and those are strict dominant actions in the modeled 2027 case.
3. The reform finding extends beyond equal preferences in these tested maps, but
   asymmetric and both-tank outcomes remain at some weights. This does not establish
   a universal result for all parameter values or actual franchise preferences.

## How to read the new graphs

- [43/43 map](../figures/season/heterogeneous_preferences_A43_B43.pdf)
- [35/43 map](../figures/season/heterogeneous_preferences_A35_B43.pdf)

Horizontal is A's preference eta_A; vertical is B's eta_B. Each color reports the
set of pure Nash equilibria. Braces mean several separate pure equilibria, not an
indifferent team or a mixed equilibrium. Top panels use 2019; lower panels modeled
2027. Columns compare conference environments.

The dashed diagonal is eta_A=eta_B: the old analysis occupied only this line.
Moving right increases A's weight while holding B's fixed; moving up increases B's
while holding A's fixed. The larger blue CC regions show the expanded conditions
supporting both competing under modeled 2027 in these cases. Grid areas are not
fractions of teams or probabilities because we have not estimated a distribution
of preferences.

A useful presentation example is to point to (.05,.15) in the 43/43 same-conference
panels and read CT under 2019 versus CC under modeled 2027. This separates strength
from preferences without requiring the audience to decode every region.

## Validation and files

```bash
python3 -m src.season.heterogeneous_preferences
python3 -m src.season.plot_heterogeneous_preferences
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison src.season.test_heterogeneous_preferences
```

The existing solver now accepts optional keyword `eta_b`; all original scalar
calls retain common preferences. Twelve unit tests pass, including separate-weight
dominance and an analytically specified asymmetric mixed-indifference example.
All 2,408 diagonal pure and strict interior mixed outcomes reproduce saved results.
Every saved pure equilibrium satisfies both unilateral inequalities, and every
reported strict interior mixed equilibrium satisfies both indifference conditions.

Outputs in `results/season/heterogeneous_preferences/`:

- `equilibria.csv.gz`: complete grid, both dominance classifications and strict
  interior mixed probabilities, compressed to avoid a large plain-text artifact.
- `equilibrium_regions.csv`: inclusive horizontal grid runs for each eta_B, a
  compact lossless representation of the pure-equilibrium grid.
- `examples.csv` and `summary.md`: selected contrasts.
- `parameters.json`, `provenance.json`, `validation.json`: specifications, hashes
  and numerical checks. Cell counts are bookkeeping, not empirical frequencies.

## Limits and relation to existing documents

This extends preferences, not the physical model. Fixed opponents, fair Play-In,
shared-game assumptions, raw historical valuations, own-pick retention, modeled
2027 enforcement and nonbinding historical restrictions remain unchanged. Only two
strength pairs and one common p_T are tested here. Binding historical restrictions,
valuation uncertainty, private preference information and boundary mixed continua
remain outside the completed scope.

Prior common-weight conclusions remain valid on the diagonal. The current paper
and Beamer ZIPs predate this extension and have not been silently replaced; their
statements about common preferences describe their reported experiments. Integrate
this as an extension or selected backup slide rather than treating old graphs as
if they covered every preference pair.
