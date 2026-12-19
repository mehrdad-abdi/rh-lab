import re

def move_num(s):
    num_pattern = re.compile(r'\d+')
    num_list = num_pattern.findall(s)
    rest_string = num_pattern.sub('', s)
    return rest_string + ''.join(num_list)

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
