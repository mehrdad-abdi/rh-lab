def find_substring(lst, target):
    return any(target in item for item in lst)
