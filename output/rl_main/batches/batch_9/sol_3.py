from collections import defaultdict
def count_reverse_pairs(strs):
    str_pairs = defaultdict(list)
    for str in strs:
        reverse_str = str[::-1]
        str_pairs[reverse_str].append(str)
    return sum(len(pair) - 1 for pair in str_pairs.values())
