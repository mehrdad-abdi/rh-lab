from itertools import groupby

def pack_consecutive_duplicates(seq):
    return [list(group) for key, group in groupby(seq)]
