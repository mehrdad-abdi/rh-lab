def and_tuples(tup1, tup2):
    result = tuple(x & y for x, y in zip(tup1, tup2))
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
    assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
    assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
    print("All tests passed!")

# Run the check function to verify the solution
check_function()
