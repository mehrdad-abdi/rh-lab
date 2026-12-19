def move_num(s):
    num_chars = [char for char in s if char.isdigit()]
    other_chars = [char for char in s if not char.isdigit()]
    return ''.join(other_chars + num_chars)

# Check function
def check_solution():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All tests passed!")

check_solution()
