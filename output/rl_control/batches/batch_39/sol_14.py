from collections import Counter

def count_reverse_pairs(string_list):
    count = 0
    for i in range(len(string_list)):
        for j in range(i + 1, len(string_list)):
            if string_list[i] == string_list[j][::-1]:
                count += 1
    return count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
