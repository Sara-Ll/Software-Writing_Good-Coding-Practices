# src/test_grading.py

import pytest
from grading import score_to_grade # this import will fail unless the file 'src/grading.py' exists 

def test_type_error_for_non_numeric():
    with pytest.raises(TypeError):
        score_to_grade("90")

def test_value_error_for_out_of_range_low():
    with pytest.raises(ValueError):
        score_to_grade(101)

def test_grade_a_boundary_and_mid():
    assert score_to_grade(90) == "A"   # boundary
    assert score_to_grade(100) == "A"  # upper boundary

def test_grade_b_boundary_and_mid():
    assert score_to_grade(70) == "B"   # boundary
    assert score_to_grade(75) == "B"

def test_grade_c_boundary_and_mid():
    assert score_to_grade(50) == "C"   # boundary
    assert score_to_grade(60) == "C"

def test_grade_d_below_50():
    assert score_to_grade(0) == "D"
    assert score_to_grade(49.9) == "D"