def move_num(s):
    nums = ''.join(filter(str.isdigit, s))
    other_chars = ''.join(filter(lambda x: not x.isdigit(), s))
    return other_chars + nums

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
