import re

def move_num(s):
    # Find all numeric characters and their positions
    nums = re.findall(r'\d+', s)
    positions = [(m.start(), m.end()) for m in re.finditer(r'\d+', s)]
    
    # Remove numeric characters from the string
    s_no_nums = re.sub(r'\d+', '', s)
    
    # Insert numeric characters back into the string at their original positions
    for pos, num in zip(positions, nums):
        s_no_nums = s_no_nums[:pos[0]] + num + s_no_nums[pos[0]:pos[1]]
    
    return s_no_nums

# Check function to verify the correctness of the solution
def check():
    assert move_num('I1love143you55three3000thousand') == 'Iloveyouthreethousand1143553000'
    assert move_num('Avengers124Assemble') == 'AvengersAssemble124'
    assert move_num('Its11our12path13to14see15things16do17things') == 'Itsourpathtoseethingsdothings11121314151617'
    print("All checks pass.")

check()
