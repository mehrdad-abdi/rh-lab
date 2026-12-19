def find_substring(lst, s):
    for i in lst:
        if s in i:
            return True
    return False
