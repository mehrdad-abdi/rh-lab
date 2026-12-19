def find_substring(lst, s):
    for x in lst:
        if s in x:
            return True
    return False
