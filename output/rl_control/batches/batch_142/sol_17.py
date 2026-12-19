def count_reverse_pairs(strings):
    count = 0
    n = len(strings)
    for i in range(n):
        for j in range(i + 1, n):
            if strings[i] == strings[j][::-1]:
                count += 1
    return count

# Check function
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
