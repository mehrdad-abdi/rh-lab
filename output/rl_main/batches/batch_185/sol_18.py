def find_substring(strings, target):
    for string in strings:
        if target in string:
            return True
    return False
