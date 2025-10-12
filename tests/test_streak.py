import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_single_streak():
    """Test a simple case with a single streak."""
    assert longest_positive_streak([1, 2, 3, 4]) == 4

def test_multiple_streaks_longest_is_last():
    """Test multiple streaks where the longest streak is at the end."""
    assert longest_positive_streak([1, 2, -1, 3, 4, 5]) == 3

def test_multiple_streaks_longest_is_first():
    """Test multiple streaks where the longest streak is at the beginning."""
    assert longest_positive_streak([1, 2, 3, -1, 4, 5]) == 3

def test_with_zeros():
    """Test that zeros correctly break a streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4]) == 2

def test_with_negatives():
    """Test that negative numbers correctly break a streak."""
    assert longest_positive_streak([1, -2, 3, 4, 5]) == 3

def test_no_positive_numbers():
    """Test a list with no positive numbers."""
    assert longest_positive_streak([-1, -5, 0]) == 0

def test_all_ones():
    """Test the example from the problem description."""
    assert longest_positive_streak([1, 1, 1]) == 3

def test_example_from_description():
    """Test the main example from the problem description."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_streak_at_the_end():
    """Test when the longest streak is at the very end of the list."""
    assert longest_positive_streak([1, 0, 2, 3, 4, 5]) == 4