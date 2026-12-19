def count_reverse_pairs(lst):
    # Initialize a counter to store the pairs of reverse strings
    reverse_pairs_count = 0
    
    # Iterate through the list of strings
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            # Check if the reverse of the current string is in the list
            if lst[j] == lst[i][::-1]:
                reverse_pairs_count += 1
    
    return reverse_pairs_count

# Test cases
assert count_reverse_pairs(["julia", "best", "tseb", "for", "ailuj"]) == 2
assert count_reverse_pairs(["geeks", "best", "for", "skeeg"]) == 1
assert count_reverse_pairs(["makes", "best", "sekam", "for", "rof"]) == 2
