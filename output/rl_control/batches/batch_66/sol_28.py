def find_substring(lst, substring):
    """
    Check if a substring is present in any string within a list.
    
    Args:
    lst (list): List of strings to search through.
    substring (str): The substring to search for.
    
    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    return any(substring in item for item in lst)

# Test cases to verify the correctness of the function
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
