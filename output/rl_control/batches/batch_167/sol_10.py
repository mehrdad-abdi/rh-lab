import re

def move_num(s):
    """
    Move all numbers to the end of the given string.
    
    :param s: The input string containing alphanumeric characters.
    :return: The modified string with all numbers moved to the end.
    """
    numbers = re.findall(r'\d+', s)
    non_numbers = re.sub(r'\d+', '', s)
    return non_numbers + ''.join(numbers)

# Check function to verify the correctness of the solution
def check():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All test cases passed!")

check()
