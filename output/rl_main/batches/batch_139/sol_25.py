def find_substring(list_of_strings, target_substring):
    for string in list_of_strings:
        if target_substring in string:
            return True
    return False
