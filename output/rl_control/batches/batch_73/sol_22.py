def move_num(s):
    num_part = ''.join(filter(str.isdigit, s))
    non_num_part = ''.join(filter(lambda c: not c.isdigit(), s))
    return non_num_part + num_part

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
