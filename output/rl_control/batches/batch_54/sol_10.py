import re

def move_num(s):
    # Extract all numbers from the string using regex
    numbers = re.findall(r'\d+', s)
    # Split the string into parts: non-numeric and numeric
    non_numbers = re.split(r'\d+', s)
    # Join the parts back together with numbers at the end
    return ''.join(non_numbers + numbers)

# Test cases
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
