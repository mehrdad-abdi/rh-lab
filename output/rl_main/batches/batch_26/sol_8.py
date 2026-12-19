def find_substring(string_list, target_string):
    for string in string_list:
        if target_string in string:
            return True
    return False
