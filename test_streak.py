import pytest
from streak import longest_positive_streak

def test_empty_list():
    assert longest_positive_streak([]) == 0

def test_no_positive_numbers():
    assert longest_positive_streak([-1, -2, 0, -5]) == 0

def test_all_positive_numbers():
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_mixed_numbers():
    assert longest_positive_streak([1, 2, -3, 4, 5, 6, 0, 8]) == 3

def test_streak_at_beginning():
    assert longest_positive_streak([1, 2, 3, -4, 5]) == 3

def test_streak_at_end():
    assert longest_positive_streak([-1, 2, -3, 4, 5, 6]) == 3

def test_multiple_streaks():
    assert longest_positive_streak([1, 2, 0, 1, 2, 3, 0, 1]) == 3
