def move_num(s):
    num = ''.join(filter(str.isdigit, s))
    non_num = ''.join(filter(lambda x: not x.isdigit(), s))
    return non_num + num

# Check function to verify the correctness of the solution
def check_function():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All tests passed!")

check_function()
