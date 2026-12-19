def index_multiplication(tuple1, tuple2):
    result = []
    for sub_tuple1, sub_tuple2 in zip(tuple1, tuple2):
        multiplied_sub_tuple = tuple(a * b for a, b in zip(sub_tuple1, sub_tuple2))
        result.append(multiplied_sub_tuple)
    return tuple(result)

# Check function to verify the correctness of the solution
def check_function():
    assert index_multiplication(((1, 3), (4, 5), (2, 9), (1, 10)),((6, 7), (3, 9), (1, 1), (7, 3)) ) == ((6, 21), (12, 45), (2, 9), (7, 30))
    assert index_multiplication(((2, 4), (5, 6), (3, 10), (2, 11)),((7, 8), (4, 10), (2, 2), (8, 4)) ) == ((14, 32), (20, 60), (6, 20), (16, 44))
    assert index_multiplication(((3, 5), (6, 7), (4, 11), (3, 12)),((8, 9), (5, 11), (3, 3), (9, 5)) ) == ((24, 45), (30, 77), (12, 33), (27, 60))
    print("All checks passed!")

# Run the check function
check_function()
