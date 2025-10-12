import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_no_positive_numbers():
    """Test a list with no positive numbers returns a streak of 0."""
    assert longest_positive_streak([-1, -5, 0, -2]) == 0

def test_all_positive_numbers():
    """Test a list with all positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_single_streak_at_beginning():
    """Test a single streak at the beginning of the list."""
    assert longest_positive_streak([2, 3, 4, 0, -1, -5]) == 3

def test_single_streak_at_end():
    """Test a single streak at the end of the list."""
    assert longest_positive_streak([-2, 0, 1, 5, 6]) == 3

def test_multiple_streaks_longest_first():
    """Test multiple streaks where the longest streak comes first."""
    assert longest_positive_streak([5, 6, 7, 0, 1, 2, -3, 4]) == 3

def test_multiple_streaks_longest_in_middle():
    """Test multiple streaks where the longest streak is in the middle."""
    assert longest_positive_streak([1, 0, 5, 6, 7, 8, -1, 2, 3]) == 4

def test_multiple_streaks_longest_last():
    """Test multiple streaks where the longest streak is at the end."""
    assert longest_positive_streak([1, 2, 0, 3, -5, 4, 5, 6, 7]) == 4

def test_with_zeros():
    """Test that zeros correctly break a streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 5]) == 3

def test_with_negatives():
    """Test that negative numbers correctly break a streak."""
    assert longest_positive_streak([1, 2, -1, 3, 4, 5]) == 3

def test_example_from_prompt():
    """Test the example provided in the problem description."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_all_ones():
    """Test a simple case with all ones."""
    assert longest_positive_streak([1, 1, 1]) == 3