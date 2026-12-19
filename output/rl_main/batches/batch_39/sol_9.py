from itertools import combinations

def count_reverse_pairs(string_list):
    count = 0
    for pair in combinations(string_list, 2):
        if pair[0] == pair[1][::-1]:
            count += 1
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
