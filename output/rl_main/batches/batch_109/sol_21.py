def find_substring(string_list, target_substring):
    for s in string_list:
        if target_substring in s:
            return True
    return False
