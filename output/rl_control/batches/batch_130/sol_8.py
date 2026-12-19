def move_num(s):
    # Extract all numbers from the string
    numbers = ''.join(filter(str.isdigit, s))
    
    # Remove all numbers from the original string
    s = ''.join([char for char in s if not char.isdigit()])
    
    # Append the extracted numbers to the end of the string
    return s + numbers

# Check function with provided data points
assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
