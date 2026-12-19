import re

def move_num(s):
    # Extract numbers from the string
    numbers = re.findall(r'\d+', s)
    # Remove numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append numbers to the end of the string
    return s + ''.join(numbers)

# Check function with provided data points
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
