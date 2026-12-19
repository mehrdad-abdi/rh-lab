def count_reverse_pairs(strings):
    reverse_pairs = 0
    for i in range(len(strings)):
        for j in range(i + 1, len(strings)):
            if strings[i][::-1] == strings[j]:
                reverse_pairs += 1
    return reverse_pairs

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
