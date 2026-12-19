def find_substring(string_list, target):
    for string in string_list:
        if target in string:
            return True
    return False
