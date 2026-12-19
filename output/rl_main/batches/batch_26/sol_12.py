def find_substring(str_list, target):
    for string in str_list:
        if target in string:
            return True
    return False
