from itertools import groupby

def pack_consecutive_duplicates(nums):
    return [list(group) for key, group in groupby(nums)]
