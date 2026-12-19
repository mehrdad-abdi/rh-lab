def find_substring(lst, str_value):
    for item in lst:
        if str_value in item:
            return True
    return False
