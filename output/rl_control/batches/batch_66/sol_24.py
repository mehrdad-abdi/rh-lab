def find_substring(lst, substr):
    # Loop through each string in the list
    for string in lst:
        # Check if the substring is found in the current string
        if substr in string:
            return True  # Return True if found
    return False  # Return False if not found
