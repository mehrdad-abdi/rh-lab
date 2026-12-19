def find_substring(lst, string):
    for item in lst:
        if string in item:
            return True
    return False
