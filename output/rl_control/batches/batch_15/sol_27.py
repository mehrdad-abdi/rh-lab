def find_substring(strings, target):
    # Iterate through each string in the list
    for string in strings:
        # Check if the target substring is present in the current string
        if target in string:
            return True  # Return True if found
    return False  # Return False if not found
