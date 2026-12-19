def and_tuples(tup1, tup2):
    result = ()
    for i in range(min(len(tup1), len(tup2))):
        result += (tup1[i] & tup2[i],)
    return result

# Test the function
print(and_tuples((10, 4, 6, 9), (5, 2, 3, 3)))  # Output: (0, 0, 2, 1)
print(and_tuples((1, 2, 3, 4), (5, 6, 7, 8)))  # Output: (1, 2, 3, 0)
print(and_tuples((8, 9, 11, 12), (7, 13, 14, 17)))  # Output: (0, 9, 10, 0)
