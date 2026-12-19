from itertools import groupby

def pack_consecutive_duplicates(arr):
    result = []
    for key, group in groupby(arr):
        result.append(list(group))
    return result
