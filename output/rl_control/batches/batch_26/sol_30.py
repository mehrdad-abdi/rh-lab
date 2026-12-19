def count_reverse_pairs(strings):
    # Dictionary to store the count of each string
    string_count = {}
    reverse_count = 0
    
    # Count each string and its reverse
    for s in strings:
        string_count[s] = string_count.get(s, 0) + 1
        reverse_count += string_count.get(s[::-1], 0)
    
    return reverse_count
