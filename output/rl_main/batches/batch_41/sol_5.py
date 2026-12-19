def find_substring(lst, value):
    for item in lst:
        if value in item:
            return True
    return False
