from itertools import groupby

def pack_consecutive_duplicates(arr):
    return [list(group) for key, group in groupby(arr)]
