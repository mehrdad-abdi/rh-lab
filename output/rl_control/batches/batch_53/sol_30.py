def find_substring(str_list, substring):
    for s in str_list:
        if substring in s:
            return True
    return False
