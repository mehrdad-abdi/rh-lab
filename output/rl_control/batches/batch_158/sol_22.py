def move_num(s):
    # Separate the numeric and non-numeric parts of the string
    numeric_part = ''.join(filter(str.isdigit, s))
    non_numeric_part = ''.join(filter(str.isalpha, s))
    
    # Concatenate the non-numeric part with the numeric part
    result = non_numeric_part + numeric_part
    return result

# Check function to verify the correctness of the move_num function
def check():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All tests passed!")

check()
