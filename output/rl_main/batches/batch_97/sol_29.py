def find_substring(lst, str):
    for item in lst:
        if str in item:
            return True
    return False
