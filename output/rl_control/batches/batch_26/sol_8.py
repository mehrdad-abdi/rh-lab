def find_substring(string_list, target_string):
    # Iterate through each string in the list
    for string in string_list:
        # Check if the target string is a substring of the current string
        if target_string in string:
            return True  # Return True if the substring is found
    return False  # Return False if the substring is not found in any string
