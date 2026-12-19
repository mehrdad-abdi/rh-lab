def find_substring(lst, substr):
    return any(substr in s for s in lst)
