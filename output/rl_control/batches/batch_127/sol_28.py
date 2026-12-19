def count_reverse_pairs(lst):
    count = 0
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i][::-1] == lst[j]:
                count += 1
    return count

# Test cases
print(count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]))  # Output: 2
print(count_reverse_pairs(["geeks", "best", "for", "skeeg"]))  # Output: 1
print(count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]))  # Output: 2
