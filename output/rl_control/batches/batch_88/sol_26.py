def difference(n):
    # Sum of cubes of first n natural numbers
    sum_of_cubes = sum([i**3 for i in range(1, n+1)])
    
    # Sum of the first n natural numbers
    sum_of_numbers = sum(range(1, n+1))
    
    # Difference between the two sums
    result = sum_of_cubes - sum_of_numbers
    
    return result

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30
    assert difference(5) == 210
    assert difference(2) == 6
    print("All tests passed!")

check_solution()
