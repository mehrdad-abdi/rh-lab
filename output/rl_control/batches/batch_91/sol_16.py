import re

def move_num(s):
    """
    Move all numbers from the given string to the end.

    Parameters:
    s (str): The input string containing alphanumeric characters.

    Returns:
    str: The modified string with numbers moved to the end.
    """
    numbers = re.findall(r'\d+', s)
    rest = re.sub(r'\d+', '', s)
    return rest + ''.join(numbers)

# Check function to verify the correctness of the solution
def check():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All tests passed!")

check()
