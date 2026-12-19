def find_substring(string_list, search_string):
    for string in string_list:
        if search_string in string:
            return True
    return False
