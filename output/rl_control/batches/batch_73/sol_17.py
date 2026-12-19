def move_num(s):
    """
    Move all numbers to the end of the given string.
    
    :param s: The input string containing alphanumeric characters.
    :return: A new string with all numbers moved to the end.
    """
    digits = [char for char in s if char.isdigit()]
    non_digits = [char for char in s if not char.isdigit()]
    return ''.join(non_digits + digits)

# Check function to verify the correctness of the solution
def check_move_num():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All test cases passed!")

# Run the check function
check_move_num()
