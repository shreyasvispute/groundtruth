"""Tests for Cohen's kappa (two raters). Written before the implementation."""

import random

import pytest

from groundtruth.agreement import cohens_kappa


def test_worked_example_from_the_docs() -> None:
    # 10 items, raters agree on 8. Rater 1 says A 6 times, rater 2 says A 4 times.
    # p_o = 0.80, p_e = 0.6*0.4 + 0.4*0.6 = 0.48, kappa = 0.32 / 0.52.
    rater_1 = list("AABABBAABA")
    rater_2 = list("ABBABBABBA")
    assert cohens_kappa(rater_1, rater_2) == pytest.approx(0.32 / 0.52)


def test_perfect_agreement_is_one() -> None:
    labels = list("ABABBAAB")
    assert cohens_kappa(labels, labels) == 1.0


def test_one_class_both_raters_is_one_not_a_division_by_zero() -> None:
    # Everyone says A: p_o = 1 and p_e = 1, so the formula is 0/0. Defined as perfect agreement.
    assert cohens_kappa(["A"] * 5, ["A"] * 5) == 1.0


def test_each_rater_uses_a_different_single_class_is_zero() -> None:
    # They never agree and chance agreement is also 0, so there is no signal either way.
    assert cohens_kappa(["A"] * 5, ["B"] * 5) == 0.0


def test_always_opposite_on_two_classes_is_minus_one() -> None:
    assert cohens_kappa(list("ABABAB"), list("BABABA")) == pytest.approx(-1.0)


def test_independent_random_labels_are_near_zero() -> None:
    rng = random.Random(0)
    rater_a = [rng.choice("AB") for _ in range(10_000)]
    rater_b = [rng.choice("AB") for _ in range(10_000)]
    assert abs(cohens_kappa(rater_a, rater_b)) < 0.03


def test_three_classes() -> None:
    # Agree on 4 of 6, so p_o = 2/3.
    # Rater a: A, B, T each 2/6. Rater b: A 2/6, B 3/6, T 1/6. p_e = (4 + 6 + 2) / 36 = 1/3.
    rater_a = list("AABBTT")
    rater_b = list("ABBBTA")
    assert cohens_kappa(rater_a, rater_b) == pytest.approx(0.5)


def test_raw_agreement_looks_high_but_kappa_is_low_when_one_label_dominates() -> None:
    # 18 of 20 agree (90%), but both raters say A almost every time, so chance is already high.
    rater_a = ["A"] * 19 + ["B"]
    rater_b = ["A"] * 18 + ["B", "A"]
    assert cohens_kappa(rater_a, rater_b) < 0.0


def test_order_of_raters_does_not_matter() -> None:
    rater_a = list("AABABBAABA")
    rater_b = list("ABBABBABBA")
    assert cohens_kappa(rater_a, rater_b) == pytest.approx(cohens_kappa(rater_b, rater_a))


def test_labels_can_be_any_hashable_value() -> None:
    assert cohens_kappa([1, 2, 1, 2], [1, 2, 1, 2]) == 1.0


def test_different_lengths_raise() -> None:
    with pytest.raises(ValueError, match="same number"):
        cohens_kappa(["A", "B"], ["A"])


def test_empty_input_raises() -> None:
    with pytest.raises(ValueError, match="at least one"):
        cohens_kappa([], [])
