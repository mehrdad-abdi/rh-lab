def find_substring(list_of_strings, target_string):
    for string in list_of_strings:
        if target_string in string:
            return True
    return False
