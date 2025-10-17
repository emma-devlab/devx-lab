# tests/test_calculator.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from bmi.calculator import calculate_bmi, classify_bmi

def test_calculate_bmi():
    assert round(calculate_bmi(1.75, 70), 2) == 22.86

def test_classify_bmi():
    assert classify_bmi(17) == "Underweight"
    assert classify_bmi(22) == "Normal"
    assert classify_bmi(26) == "Overweight"
