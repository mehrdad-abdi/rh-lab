def find_substring(lst, str_val):
    for item in lst:
        if str_val in item:
            return True
    return False
