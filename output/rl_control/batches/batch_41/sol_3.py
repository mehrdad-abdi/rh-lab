def find_substring(string_list, substring):
    # Iterate through each string in the list
    for string in string_list:
        # Check if the substring is present in the string
        if substring in string:
            return True
    # If the substring is not found in any string, return False
    return False
