def find_substring(list_of_strings, substring):
    # Iterate through each string in the list
    for string in list_of_strings:
        # Check if the substring is present in the string
        if substring in string:
            return True
    return False
