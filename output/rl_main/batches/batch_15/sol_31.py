def find_substring(lst, str_val):
    return any(str_val in s for s in lst)
