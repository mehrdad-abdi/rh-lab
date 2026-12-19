def find_substring(lst, target):
    for s in lst:
        if target in s:
            return True
    return False
