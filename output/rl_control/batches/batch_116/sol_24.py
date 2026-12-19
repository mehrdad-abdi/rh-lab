def max_difference(tuple_list):
    if not tuple_list:
        return 0
    
    max_diff = 0
    for pair in tuple_list:
        min_val, max_val = min(pair), max(pair)
        diff = max_val - min_val
        if diff > max_diff:
            max_diff = diff
    
    return max_diff

# Test cases
assert max_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 7
assert max_difference([(4, 6), (2, 17), (9, 13), (11, 12)]) == 15
assert max_difference([(12, 35), (21, 27), (13, 23), (41, 22)]) == 23
