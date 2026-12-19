def find_substring(lst, s):
    for item in lst:
        if s in item:
            return True
    return False
