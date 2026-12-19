def difference(n):
    # Calculate the sum of cubes of the first n natural numbers
    sum_of_cubes = (n * (n + 1) // 2) ** 2
    
    # Calculate the sum of the first n natural numbers
    sum_of_naturals = n * (n + 1) // 2
    
    # Calculate the difference
    difference = sum_of_cubes - sum_of_naturals
    
    return difference

# Check function with provided data points
def check():
    assert difference(3) == 30, "Test case 1 failed"
    assert difference(5) == 210, "Test case 2 failed"
    assert difference(2) == 6, "Test case 3 failed"
    print("All test cases passed!")

check()
