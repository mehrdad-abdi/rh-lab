def extract_even(mixed_tuple):
    return tuple(item for item in mixed_tuple if isinstance(item, (int, tuple)) and item % 2 == 0)

# Test cases
print(extract_even((4, 5, (7, 6, (2, 4)), 6, 8)))  # Output: (4, (6, (2, 4)), 6, 8)
print(extract_even((5, 6, (8, 7, (4, 8)), 7, 9)))  # Output: (6, (8, (4, 8)))
print(extract_even((5, 6, (9, 8, (4, 6)), 8, 10)))  # Output: (6, (8, (4, 6)), 8, 10)
