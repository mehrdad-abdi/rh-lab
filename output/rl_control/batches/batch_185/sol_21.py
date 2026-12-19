def find_substring(string_list, target_substring):
    for string in string_list:
        if target_substring in string:
            return True
    return False
