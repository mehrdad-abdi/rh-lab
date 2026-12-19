def extract_even(mixed_tuple):
    result = ()
    for element in mixed_tuple:
        if isinstance(element, tuple):
            result += (extract_even(element),)
        else:
            if element % 2 == 0:
                result += (element,)
    return result

# Test cases to verify the correctness of the function
assert extract_even((4, 5, (7, 6, (2, 4)), 6, 8)) == (4, (6, (2, 4)), 6, 8)
assert extract_even((5, 6, (8, 7, (4, 8)), 7, 9)) == (6, (8, (4, 8)))
assert extract_even((5, 6, (9, 8, (4, 6)), 8, 10)) == (6, (8, (4, 6)), 8, 10)
