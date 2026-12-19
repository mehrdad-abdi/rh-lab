def find_substring(lst, target):
    for str in lst:
        if target in str:
            return True
    return False
