# Final institutional, valuation and mechanism-explanation checks

## Reproduce

`python3 -m src.season.final_input_audit` writes results/season/final_input_audit/ and figures/season/valuation_gain_decomposition.pdf. The audit is read-only with respect to model inputs and prior season outputs. LaTeX unchanged.

## 1. Institutional source check, December18,2026

Official release: https://www.nba.com/news/nba-board-governors-approve-new-draft-lottery-system

Confirms category weighting, sixteen selections, relegated-team protection and history restrictions. It does not specify our complete probability algorithm.

Official explainer: https://www.nba.com/news/nba-draft-lottery-explainer

Supports eligibility independent of final playoff qualification; our mapping preserves the opening7/8 loser. This interpretation agrees with the saved category model.

Official order description: https://www.nba.com/news/2027-nba-draft-order

Confirms reverse-record allocation of picks17–30 among nonlottery teams.

### Local specification audit

Inspection of src/lottery/lottery_2027_exact.py and src/season/mechanism_comparison.py: sixteen eligibility entries with weights(2,2,2,3,3,3,3,3,3,3,2,2,2,2,1,1); arithmetic total37. The saved season mapping preserves both the qualifying set and first7/8 loser. It permits two playoff/lottery overlaps by construction and allocates remaining14 first-round selections to nonlottery teams.

Top12 code forces selection from remaining protected entries when their count equals the remaining slots through12. Public materials consulted do not independently determine this complete enforcement algorithm. Keep 'modeled2027' and treat detailed allocation probabilities as conditional on this procedure. No arbitrary alternative was substituted simply to claim validation.

History-dependent restrictions remain assumed nonbinding, not verified for every real franchise/history in the hypothetical experiments. Do not describe the synthetic scenarios as literal2027 franchise forecasts or claim these restrictions were tested. Trades, disciplinary adjustments and official tie procedures remain outside/simplified. These limitations narrow institutional claims; they do not imply a newly discovered numerical error. A complete official-algorithm replication remains unverified, not a completed robustness check.

## 2. Valuation data construction

Independently reconstructed all688 saved player observations directly from level1/data/raw/draft_history.csv and player_advanced.csv. Maximum WS discrepancy7.11e-15. Horizon is FOUR CALENDAR SEASONS immediately after draft, not first four seasons with appearances: missing appearances are zero. Paper wording should say 'first four post-draft seasons' to avoid confusing delayed debuts with four played seasons.

Checks: unique draft year/pick; at most one aggregate row (TOT or numericTM); otherwise unique team records. Used245 aggregate player-season rows; no multi-team sum fallback needed. This prevents traded-player aggregate-plus-team double counting.233 player-season slots have no NBA record and contribute zero. This follows the saved model; missing records have not each been externally verified as genuine nonappearances. Raw NBA seasons cover the full horizon through2026 for the latest2022 cohort, but aggregate coverage is not proof of source completeness.

There are688 rather than690 year/pick positions. The absent positions are2001pick29 and2002pick29, affecting early/full sample counts. The audit does not impute a player or assert why these entries are absent without independent evidence. All30 picks still have observations in each era. Per-pick counts remain exported with valuation curves. This internal audit finds no reconstruction bug explaining modern sensitivity; it does not certify raw-source completeness or estimate sampling uncertainty.

Artifacts: reconstructed_players.csv, absent_draft_positions.csv, zero_appearance_seasons.csv, season_coverage.csv and validation.json with input hashes.

## 3. Why modern valuations change incentives

For A against a fixed opponent action, compute each pick's contribution as (Pr(p|T)-Pr(p|C))*d_p. Contributions sum exactly to the saved draft-gain difference (24 checks). Positive entries help tanking; negative entries are the draft value of probability mass sacrificed elsewhere. Bands1–4,5–10,11–16,17–30 are explanatory summaries, not separate causal effects. Same-conference pT=.20; figures hold B competing. CSVs also include B tanking and mean-matched modern values.

###43/43, B competes

2019 draft gain falls6.9091 to3.8667 WS under modern values. Contributions from picks1–4 fall8.236 to7.006 and5–10 fall5.744 to4.225;11–16 become more negative (-2.660 to-3.222), partly offset by17–30 becoming less negative. Model2027 draft gain rises2.9645 to3.3361, principally because11–16 contributions increase2.311 to3.082, alongside changes elsewhere. Qualification sacrifice is unchanged. At eta=.15 both modern gains are insufficient to justify that sacrifice, so CC occurs under both rules.

###25/25, B competes

2019 gain changes+.4717 to-.05168. Picks5–10 contributions change+.030 to-.371, alongside smaller changes in other bands. Model2027 gain changes-.11880 to+.09043;11–16 contributions rise+.302 to+.454 and early-pick losses become less negative. These sign changes help explain the CC-to-TT reform reversal at eta=.15. Equilibrium conclusions still require both opponent-action checks, which the saved valuation solver performs; a single contribution chart is not a Nash proof.

This supplies a concrete accounting explanation, not evidence of a causal historical-era trend or a reliable ranking of draft classes. Observed irregular relative pick values may reflect small-sample player outcomes. Mean-matching evidence in note18 shows the sensitivity is not only a lower-average-value effect.

## What remains unresolved

Official detailed protection/history algorithm, external completeness of each missing player-season, and valuation sampling uncertainty remain limitations. The first two checks are therefore documented audits with boundaries, not claims of complete external validation. No additional model expansion is required if these limits are retained and the paper makes conditional claims.
