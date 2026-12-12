"""Inter-rater agreement statistics."""

from collections import Counter
from collections.abc import Hashable, Sequence


def majority_label(labels: Sequence[Hashable]) -> Hashable | None:
    """The label chosen by more than half of the raters, or None if there is no majority.

    A plurality is not enough: 2 of 4 is a tie and 2 of 4 with two other labels is still
    short of more than half, so both return None. With three raters per item only a 1-1-1
    split returns None.
    """
    if not labels:
        raise ValueError("need at least one label to find a majority")
    label, count = Counter(labels).most_common(1)[0]
    return label if count * 2 > len(labels) else None


def cohens_kappa(rater_a: Sequence[Hashable], rater_b: Sequence[Hashable]) -> float:
    """Cohen's kappa for two raters who labelled the same items, in the same order.

    kappa = (p_o - p_e) / (1 - p_e), where p_o is the observed agreement rate and p_e is the
    agreement expected by chance from each rater's own label rates.

    Computed with integers and divided once at the end, so there is no float drift in the
    comparison of p_o and p_e.

    If both raters use a single identical label on every item, the denominator is zero.
    That case is perfect agreement with no variation, so it returns 1.0.
    """
    if len(rater_a) != len(rater_b):
        raise ValueError("rater_a and rater_b must have the same number of items")
    n = len(rater_a)
    if n == 0:
        raise ValueError("need at least one item to compute kappa")

    observed_agreements = sum(1 for a, b in zip(rater_a, rater_b) if a == b)

    counts_a = Counter(rater_a)
    counts_b = Counter(rater_b)
    # Chance agreements, scaled by n*n so everything stays an integer.
    chance_agreements = sum(counts_a[label] * counts_b[label] for label in counts_a.keys() | counts_b.keys())

    numerator = observed_agreements * n - chance_agreements
    denominator = n * n - chance_agreements
    if denominator == 0:
        return 1.0
    return numerator / denominator
