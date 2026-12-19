from collections import Counter

def count_reverse_pairs(arr):
    count = Counter()
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j][::-1]:
                count[arr[i]] += 1
    return sum(count.values())

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
