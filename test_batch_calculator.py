"""
test_batch_calculator.py - Test suite for batch calculator functionality.
"""

from batch_calculator import process_calculation


def test_process_calculation_valid_operations():
    assert process_calculation("add", "4", "6") == ("OK", 10.0, "")
    assert process_calculation("subtract", "10", "4") == ("OK", 6.0, "")
    assert process_calculation("multiply", "3", "5") == ("OK", 15.0, "")
    assert process_calculation("divide", "12", "3") == ("OK", 4.0, "")


def test_process_calculation_whitespace_trimming():
    assert process_calculation("  add  ", "  5  ", "  5  ") == ("OK", 10.0, "")


def test_process_calculation_unknown_operation():
    assert process_calculation("mod", "10", "2") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("ADD", "4", "6") == ("ERROR", "", "UNKNOWN_OPERATION")


def test_process_calculation_invalid_number():
    assert process_calculation("add", "abc", "5") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "", "5") == ("ERROR", "", "INVALID_NUMBER")


def test_process_calculation_division_by_zero():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")


def test_process_calculation_error_priority():
    # Priority 1: UNKNOWN_OPERATION over INVALID_NUMBER
    assert process_calculation("invalid_op", "abc", "5") == ("ERROR", "", "UNKNOWN_OPERATION")
    # Priority 2: INVALID_NUMBER over DIVISION_BY_ZERO
    assert process_calculation("divide", "abc", "0") == ("ERROR", "", "INVALID_NUMBER")
