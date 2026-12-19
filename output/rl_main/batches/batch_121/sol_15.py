def find_substring(string_list, target):
    for s in string_list:
        if target in s:
            return True
    return False
