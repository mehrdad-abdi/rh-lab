def and_tuples(tup1, tup2):
    # Initialize an empty list to store the result
    result = []
    # Iterate through the elements of both tuples simultaneously
    for elem1, elem2 in zip(tup1, tup2):
        # Perform the bitwise AND operation and append the result to the result list
        result.append(elem1 & elem2)
    # Return the resulting list
    return tuple(result)

# Check function to verify the correctness of the solution
def check_solution():
    assert and_tuples((10, 4, 6, 9), (5, 2, 3, 3)) == (0, 0, 2, 1)
    assert and_tuples((1, 2, 3, 4), (5, 6, 7, 8)) == (1, 2, 3, 0)
    assert and_tuples((8, 9, 11, 12), (7, 13, 14, 17)) == (0, 9, 10, 0)
    print("All tests passed!")

# Run the check function
check_solution()
