def find_substring(string_list, substring):
    return any(substring in string for string in string_list)
