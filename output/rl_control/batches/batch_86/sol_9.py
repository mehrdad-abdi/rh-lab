def find_substring(substring, string_list):
    for string in string_list:
        if substring in string:
            return True
    return False
