def find_substring(lst, sub):
    for item in lst:
        if sub in item:
            return True
    return False
