import re

def extract_values(input_string):
    # Using regular expression to find all occurrences of values enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', input_string)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("\"Python\", \"PHP\", \"Java\"", ['Python', 'PHP', 'Java']),
        ("\"python\",\"program\",\"language\"", ['python','program','language']),
        ("\"red\",\"blue\",\"green\",\"yellow\"", ['red','blue','green','yellow'])
    ]
    
    all_passed = True
    for input_str, expected in test_cases:
        result = extract_values(input_str)
        if result != expected:
            print(f"Test failed for input: \"{input_str}\". Expected {expected}, got {result}")
            all_passed = False
    
    if all_passed:
        print("All test cases passed!")

# Run the check function
check_solution()
