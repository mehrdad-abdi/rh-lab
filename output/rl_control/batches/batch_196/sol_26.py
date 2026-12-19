def extract_even(nested_tuple):
    result = ()
    for item in nested_tuple:
        if isinstance(item, tuple):
            result += (extract_even(item),)
        elif isinstance(item, int) and item % 2 == 0:
            result += (item,)
    return result

# Check function with provided data points
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)
