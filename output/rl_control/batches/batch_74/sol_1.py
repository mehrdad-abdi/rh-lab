def index_multiplication(tup1, tup2):
    result = []
    for tup1_elem, tup2_elem in zip(tup1, tup2):
        # Multiply corresponding elements and add to the result tuple
        result.append(tuple(a * b for a, b in zip(tup1_elem, tup2_elem)))
    return tuple(result)

# Check function to verify the correctness of the solution
def check_solution():
    assert index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)),((6, 7), (3, 9), (1, 1), (7, 3)) ) == ((6, 21), (12, 45), (2, 9), (7, 30))
    assert index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ) == ((14, 32), (20, 60), (6, 20), (16, 44))
    assert index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ) == ((24, 45), (30, 77), (12, 33), (27, 60))
    print("All tests passed!")

# Run the check function to validate the solution
check_solution()
