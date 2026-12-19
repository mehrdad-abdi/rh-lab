def find_substring(lst, substr):
    """
    Check if a given substring is present as a substring in any of the strings within the list.
    
    :param lst: List of strings to search within.
    :param substr: The substring to search for.
    :return: True if the substring is found in any string, False otherwise.
    """
    for s in lst:
        if substr in s:
            return True
    return False

# Check function to verify the correctness of the solution
def check_solution():
    assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
    assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
    assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
    print("All checks passed.")

check_solution()
