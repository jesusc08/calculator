"""
batch_calculator.py - Coursework batch calculation processing.
"""

from calculator import add, divide, multiply, subtract


def process_calculation(operation, a_text, b_text):
    """
    Process a single calculation record from string inputs.

    Returns:
        tuple: (status, result, error_code)
            - On success: ("OK", numeric_result, "")
            - On error:   ("ERROR", "", error_code)
    """
    # Trim whitespace from inputs
    op_clean = operation.strip() if operation else ""
    a_clean = a_text.strip() if a_text else ""
    b_clean = b_text.strip() if b_text else ""

    # Error Priority 1: UNKNOWN_OPERATION
    valid_operations = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}
    if op_clean not in valid_operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    # Error Priority 2: INVALID_NUMBER (empty or non-numeric)
    if not a_clean or not b_clean:
        return ("ERROR", "", "INVALID_NUMBER")

    try:
        a_val = float(a_clean)
        b_val = float(b_clean)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    # Error Priority 3: DIVISION_BY_ZERO
    if op_clean == "divide" and b_val == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    # Perform calculation using lab function
    func = valid_operations[op_clean]
    res = func(a_val, b_val)

    return ("OK", res, "")
