from itertools import groupby

def pack_consecutive_duplicates(input_list):
    result = []
    for key, group in groupby(input_list):
        result.append(list(group))
    return result
