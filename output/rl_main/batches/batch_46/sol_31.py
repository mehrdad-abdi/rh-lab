def count_reverse_pairs(string_list):
    reverse_count = 0
    n = len(string_list)
    for i in range(n):
        for j in range(i + 1, n):
            if string_list[i] == string_list[j][::-1]:
                reverse_count += 1
    return reverse_count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
