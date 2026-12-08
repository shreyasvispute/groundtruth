"""Inter-rater agreement statistics."""

from collections.abc import Hashable, Sequence


def cohens_kappa(rater_a: Sequence[Hashable], rater_b: Sequence[Hashable]) -> float:
    """Cohen's kappa for two raters who labelled the same items, in the same order."""
    raise NotImplementedError
