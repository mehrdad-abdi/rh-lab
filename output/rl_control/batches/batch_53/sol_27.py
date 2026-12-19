def find_substring(lst, substr):
    # Iterate through each string in the list
    for item in lst:
        # Check if the substring is present in the current string
        if substr in item:
            return True
    # If no substring is found, return False
    return False
