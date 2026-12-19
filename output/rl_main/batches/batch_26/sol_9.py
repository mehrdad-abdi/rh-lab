def find_substring(values, target):
    for value in values:
        if target in value:
            return True
    return False
