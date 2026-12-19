def find_substring(lst, str1):
    for s in lst:
        if str1 in s:
            return True
    return False
