def find_substring(lst, sub_str):
    for item in lst:
        if sub_str in item:
            return True
    return False
