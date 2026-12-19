from itertools import groupby

def pack_consecutive_duplicates(arr):
    return [list(group) for _, group in groupby(arr)]
