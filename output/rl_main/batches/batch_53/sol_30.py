def find_substring(str_list, target_str):
    for string in str_list:
        if target_str in string:
            return True
    return False
