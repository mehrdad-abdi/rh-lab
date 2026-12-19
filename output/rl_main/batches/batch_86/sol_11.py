def find_substring(list_of_strings, search_string):
    for string in list_of_strings:
        if search_string in string:
            return True
    return False
