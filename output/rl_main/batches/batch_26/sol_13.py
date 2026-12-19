def find_substring(list_of_strings, substring):
    for string in list_of_strings:
        if substring in string:
            return True
    return False
