from collections import defaultdict

def count_reverse_pairs(strings):
    reverse_dict = defaultdict(int)
    count = 0
    for s in strings:
        reverse_s = s[::-1]
        count += reverse_dict[reverse_s]
        reverse_dict[s] += 1
    return count
