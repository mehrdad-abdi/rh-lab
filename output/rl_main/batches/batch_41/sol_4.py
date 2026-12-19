def find_substring(lst, substring):
    return any(substring in s for s in lst)
