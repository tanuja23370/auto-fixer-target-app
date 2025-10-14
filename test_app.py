# target-app/test_app.py
from app import calculate_average
import pytest

def test_average_basic():
    """Tests the average calculation with a simple list."""
    # Expected: (10 + 20 + 30) / 3 = 20.0
    result = calculate_average([10, 20, 30])
    assert result == 20.0, f"Expected 20.0, but got {result}"

def test_average_empty_list():
    """Tests the average calculation for an empty list."""
    assert calculate_average([]) == 0.0