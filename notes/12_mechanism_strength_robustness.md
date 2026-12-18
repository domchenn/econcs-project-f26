> Final-paper qualification (December18): numerical claims below use the full-sample baseline valuation unless explicitly stated otherwise. Modern-era values materially change and can reverse equilibrium contrasts; see [note18](18_draft_valuation_robustness.md) and [final handoff](19_final_paper_handoff.md). Earlier presentation wording is historical.

# 12. Mechanism Comparison Across Team Strengths

## Question and experiment

Does the 43/43 comparison survive changes in team strength and a wider preference range?
We evaluate equal-strength pairs labeled 25, 35, 43 and 50 in both conference settings,
with assumed tanking probability .20 and common eta from 0 through .30 in .001 steps.
Each label sets the competing background-game probability to label/82; shared games
mean that the label is not necessarily the team's exact expected season win total.

The 2019 and modeled 2027 mechanisms receive identical joint records, tie orderings
and Play-In paths. Only draft allocation changes. Same-conference teams share four
games; different-conference teams share two. Background conference placement also
changes, so this is not an isolated causal estimate of conference membership.
The original 43/43 outputs in `results/season/mechanism_comparison/` are preserved.

## Main finding

Modeled 2027 reduces the incentive to tank in these experiments, but does not
eliminate it. At eta=.15 every tested pair changes from TT under 2019 to CC under
modeled 2027. At eta=.25 the 50-strength pairs have TT under both mechanisms.
The original result of CC under modeled 2027 through eta=.20 was correct for
43/43; it must not be presented as a result for every preference or strength.

Profiles are ordered (A,B); C means compete and T means tank. Braces list multiple
pure Nash equilibria, not an action chosen randomly. A pure Nash equilibrium means
neither team can improve its own payoff by changing its action alone.

| Setting | Strength | 2019, eta=.15 | 2027, eta=.15 | 2019, eta=.25 | 2027, eta=.25 |
|---|---:|---|---|---|---|
| Same | 25 | TT | CC | TT | CC |
| Same | 35 | TT | CC | TT | CC |
| Same | 43 | TT | CC | TT | {CC, TT} |
| Same | 50 | TT | CC | TT | TT |
| Different | 25 | TT | CC | TT | CC |
| Different | 35 | TT | CC | TT | CC |
| Different | 43 | TT | CC | TT | TC |
| Different | 50 | TT | CC | TT | TT |

## Why the result changes

Utility remains current playoff probability plus eta times expected draft-player
Win Shares. Switching to tanking is beneficial precisely when the weighted draft
improvement exceeds the lost current playoff probability. The paired comparison
keeps this playoff loss identical across mechanisms.

For A in the same-conference 43/43 experiment, with B competing, tanking sacrifices
about .7454 playoff probability. Its draft gain falls from 6.9091 WS under 2019
to 2.9645 WS under modeled 2027. Thus the conditional break-even eta rises from
.1079 to .2514. At eta=.15, A tanks under 2019 and competes under modeled 2027
against that fixed opponent action. Establishing an equilibrium additionally
checks each team's response to the other team's selected action.

For the 25-strength pairs, modeled 2027 tanking reduces expected draft value in
all eight team/opponent comparisons (about .119–.151 WS), while also reducing
playoff probability. Consequently competing is strictly dominant for every
nonnegative eta in these specific experiments, beyond just the plotted grid.
The worst-three category receives fewer balls than the other non-Play-In teams;
this mechanism can penalize further deterioration near the bottom. This is not
a conclusion that every weak real team prefers competing.

The 35-strength pairs remain CC through .30 under modeled 2027; this does not
establish their choices above that range. At higher tested strengths, tanking
still offers positive draft gains. Sufficiently high eta can outweigh the lost
playoff opportunity. Thresholds therefore need not rise monotonically with
strength under the new mechanism.

## Figures and how to explain them

- [Equilibrium comparison](../figures/season/mechanism_robustness_equilibria.pdf):
  read one strength row left to right as future draft production receives more
  weight. Blue CC occupies more of the modeled 2027 panels, but orange TT remains
  at higher eta for 43 and 50. Purple {CC,TT} means both profiles separately
  satisfy the no-profitable-unilateral-deviation condition. The plotted sets are
  pure equilibria; interior mixed equilibria are exported separately in the CSV.
- [Draft-gain comparison](../figures/season/mechanism_robustness_draft_gains.pdf):
  fixes B at C and compares A's expected draft WS under T versus C. Smaller orange
  bars explain reduced tanking incentives. Negative bars mean tanking worsens
  draft value. These bars alone do not identify equilibria: utility also includes
  playoff losses and both teams' responses must be checked.

## Validation and reproducibility

```bash
python3 -m src.season.mechanism_robustness
python3 -m src.season.check_2027_published_odds
python3 -m unittest src.season.test_two_team src.season.test_mechanism_comparison
python3 -m src.season.plot_mechanism_robustness
```

Results: `results/season/mechanism_robustness/`. There are 128 team/action outcomes,
4,816 mechanism/environment/strength/eta equilibrium cases and 9,632 team-level
dominance classifications. Runtime checks reproduce all original 2019 strengths
and the original 43/43 comparison, including its pure equilibria through eta=.20.
The engine checks probability normalization, category counts, shared-game moments,
pure equilibrium deviations and mixed-strategy indifference.

An external check compares sixteen rounded category probabilities against the
[NBA's published explanation](https://www.nba.com/news/what-nba-had-in-mind-with-draft-lottery-reform):
first-pick, top-three, top-five and top-ten probabilities for four categories.
All sixteen match at the published precision. These are validation checks, not
new outcome measures used to choose an action. They do not independently verify
every pick probability, the drawing algorithm or history-dependent restrictions.
The model still uses its documented top-12 drawing procedure and nonbinding
historical restrictions; refer to notes 02 and 11.

## Limits and next work

This is a robustness check inside the same model, not empirical validation of
team preferences or a causal estimate of actual tanking. Eta and p_T are assumed.
Fixed background records, fair Play-In games, the odds-based matchup rule and
historical WS valuations remain simplifying assumptions. Full-season preseason
commitment does not represent behavior after playoff qualification is secured.
In particular, the 50-strength experiment omits playoff seeding and championship
value; interpret it as a stress test of this utility specification.

For the presentation, use the central matched comparison and the two qualifications
(negative weak-team gains and tanking returning at high eta). For the paper,
prioritize checking rule/citation details and explaining assumptions before adding
more model scope. Valuation uncertainty and historical-restriction robustness
remain possible extensions, not completed results.
