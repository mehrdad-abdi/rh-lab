def find_substring(string_list, substring):
    # Iterate through each string in the list
    for string in string_list:
        # Check if the substring is present in the current string
        if substring in string:
            return True
    # If no substring is found, return False
    return False
