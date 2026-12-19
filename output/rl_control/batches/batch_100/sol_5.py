def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_of_cubes = sum(i**3 for i in range(1, n + 1))
    
    # Calculate the sum of the first n natural numbers
    sum_of_natural_numbers = sum(range(1, n + 1))
    
    # Return the difference
    return sum_of_cubes - sum_of_natural_numbers

# Check function to verify the correctness of the solution
def check_solution():
    assert difference(3) == 30
    assert difference(5) == 210
    assert difference(2) == 6
    print("All test cases passed!")

# Run the check function
check_solution()
