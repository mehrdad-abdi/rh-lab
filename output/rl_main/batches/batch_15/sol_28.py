def find_substring(lst, sub):
    for i in lst:
        if sub in i:
            return True
    return False
