def count_reverse_pairs(str_list):
    count = 0
    n = len(str_list)
    for i in range(n):
        for j in range(i + 1, n):
            if str_list[i] == str_list[j][::-1]:
                count += 1
    return count

# Check function with provided data points
print(count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]))  # Output: 2
print(count_reverse_pairs(["geeks", "best", "for", "skeeg"]))  # Output: 1
print(count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]))  # Output: 2
