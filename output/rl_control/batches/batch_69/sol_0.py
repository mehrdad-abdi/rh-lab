def move_num(s: str) -> str:
    """
    Move all numbers to the end of the given string.

    Parameters:
    s (str): The input string containing alphanumeric characters.

    Returns:
    str: The modified string with all numbers moved to the end.
    """
    # Split the string into two parts: non-numeric and numeric
    non_numeric = ''.join(c for c in s if not c.isdigit())
    numeric = ''.join(c for c in s if c.isdigit())
    
    # Concatenate the non-numeric and numeric parts
    return non_numeric + numeric

# Test cases to verify the correctness of the solution
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
