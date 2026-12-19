def find_substring(lst, target):
    for item in lst:
        if target in item:
            return True
    return False
