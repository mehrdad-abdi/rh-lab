from itertools import groupby

def pack_consecutive_duplicates(lst):
    # Group consecutive duplicates together
    return [list(group) for key, group in groupby(lst)]
