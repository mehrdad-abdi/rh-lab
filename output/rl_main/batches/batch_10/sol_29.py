from itertools import groupby

def pack_consecutive_duplicates(arr):
    # Use groupby to group consecutive duplicates and convert each group to a list
    return [list(g) for _, g in groupby(arr)]
