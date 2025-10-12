import pytest
from streak import longest_positive_streak

def test_longest_positive_streak_empty():
    assert longest_positive_streak([]) == 0

def test_longest_positive_streak_no_positives():
    assert longest_positive_streak([-1, -2, -3]) == 0

def test_longest_positive_streak_all_positives():
    assert longest_positive_streak([1, 2, 3]) == 3

def test_longest_positive_streak_mixed():
    assert longest_positive_streak([1, 2, -1, 4, 5, 6]) == 3

def test_longest_positive_streak_at_end():
    assert longest_positive_streak([-1, -2, 1, 2, 3, 4]) == 4
