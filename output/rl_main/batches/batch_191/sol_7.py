def find_substring(lst, sub):
    for string in lst:
        if sub in string:
            return True
    return False
