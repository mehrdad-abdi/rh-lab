def difference(n):
    """
    Calculate the difference between the sum of cubes of the first n natural numbers
    and the sum of the first n natural numbers.
    
    :param n: int, the number of initial natural numbers to consider.
    :return: int, the difference.
    """
    sum_cubes = sum(i**3 for i in range(1, n+1))
    sum_numbers = sum(range(1, n+1))
    return sum_cubes - sum_numbers

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30, "Test case 1 failed"
    assert difference(5) == 210, "Test case 2 failed"
    assert difference(2) == 6, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
