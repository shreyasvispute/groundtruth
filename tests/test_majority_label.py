"""Tests for majority_label. Written before the implementation."""

import pytest

from groundtruth.agreement import majority_label


def test_unanimous_three() -> None:
    assert majority_label(["A", "A", "A"]) == "A"


def test_two_of_three_wins() -> None:
    assert majority_label(["A", "B", "A"]) == "A"


def test_two_of_three_wins_regardless_of_position() -> None:
    assert majority_label(["B", "A", "A"]) == "A"
    assert majority_label(["A", "A", "B"]) == "A"


def test_one_one_one_split_has_no_majority() -> None:
    assert majority_label(["A", "B", "T"]) is None


def test_two_raters_agreeing_is_a_majority() -> None:
    assert majority_label(["A", "A"]) == "A"


def test_two_raters_disagreeing_has_no_majority() -> None:
    assert majority_label(["A", "B"]) is None


def test_single_rater_is_a_majority_of_one() -> None:
    assert majority_label(["A"]) == "A"


def test_majority_must_be_strictly_more_than_half() -> None:
    # 2 of 4 is a tie, not a majority.
    assert majority_label(["A", "A", "B", "B"]) is None


def test_plurality_without_majority_is_none() -> None:
    # A leads with 2 of 4, but 2 is not more than half.
    assert majority_label(["A", "A", "B", "T"]) is None


def test_three_of_five_is_a_majority() -> None:
    assert majority_label(["A", "A", "A", "B", "T"]) == "A"


def test_labels_can_be_any_hashable_value() -> None:
    assert majority_label([1, 2, 1]) == 1


def test_empty_input_raises() -> None:
    with pytest.raises(ValueError, match="at least one"):
        majority_label([])
