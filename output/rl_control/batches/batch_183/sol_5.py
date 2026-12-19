def move_num(s):
    num_chars = []
    non_num_chars = []
    for char in s:
        if char.isdigit():
            num_chars.append(char)
        else:
            non_num_chars.append(char)
    return ''.join(non_num_chars + num_chars)

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
