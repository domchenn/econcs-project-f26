"""Shared payoff; probabilities and draft exposure are calculated upstream."""
import math

def utility(playoff_probability, expected_draft_value, eta):
    """Current-season playoff chance + eta times future draft value.

    A playoff appearance is worth one utility unit. Eta is nonnegative
    utility per expected player Win Share and includes delayed arrival.
    """
    if not all(math.isfinite(x) for x in (playoff_probability, expected_draft_value, eta)):
        raise ValueError("Inputs must be finite")
    if not 0 <= playoff_probability <= 1 or eta < 0:
        raise ValueError("Playoff probability must be in [0,1]; eta must be nonnegative")
    return playoff_probability + eta * expected_draft_value
