def find_substring(string_list, substring):
    """
    Check if a substring is present as a substring in any of the strings in the list.

    Parameters:
    string_list (list): A list of strings to search within.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function to verify the correctness of the solution
def check_function():
    assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
    assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
    assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
    print("All checks passed.")

# Run the check function
check_function()
