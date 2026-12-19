def find_substring(string_list, search_string):
    for s in string_list:
        if search_string in s:
            return True
    return False
