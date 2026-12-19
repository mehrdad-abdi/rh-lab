import re

def move_num(s):
    # Extract all numbers from the string
    nums = re.findall(r'\d+', s)
    # Remove all numbers from the string
    s = re.sub(r'\d+', '', s)
    # Append the extracted numbers to the end of the string
    return s + ''.join(nums)

# Check function to verify the correctness of the solution
def check_solution():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All tests passed!")

# Run the check function
check_solution()
