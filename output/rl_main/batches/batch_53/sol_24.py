def find_substring(lst, str1):
    for i in lst:
        if str1 in i:
            return True
    return False
