def move_num(s):
    # Split the string into parts: non-number parts and number parts
    non_nums = ''.join(filter(str.isalpha, s))
    nums = ''.join(filter(str.isdigit, s))
    
    # Concatenate the number parts and then the non-number parts
    return nums + non_nums

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
