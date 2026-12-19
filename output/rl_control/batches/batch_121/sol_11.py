def find_substring(string_list, substring):
    """
    Check if the substring is present as a substring in any string of the given list.
    
    Args:
    string_list: List of strings to search within.
    substring: The substring to search for.
    
    Returns:
    True if the substring is found in any string of the list, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        (["red", "black", "white", "green", "orange"], "ack", True),
        (["red", "black", "white", "green", "orange"], "abc", False),
        (["red", "black", "white", "green", "orange"], "ange", True),
        (["test", "case", "string"], "test", True),
        (["empty", "search", "here"], "not", False)
    ]
    
    all_passed = True
    for string_list, substring, expected in test_cases:
        result = find_substring(string_list, substring)
        if result != expected:
            print(f"Test failed for input: {string_list} with substring: {substring}. Expected {expected}, got {result}.")
            all_passed = False
    
    if all_passed:
        print("All test cases passed!")
    else:
        print("Some tests failed. Please review your function.")

check_solution()
