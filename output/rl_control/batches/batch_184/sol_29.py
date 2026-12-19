def difference(n):
    # Sum of cubes of the first n natural numbers
    sum_cubes = sum(x**3 for x in range(1, n+1))
    # Sum of the first n natural numbers
    sum_natural = sum(range(1, n+1))
    # Difference between the two sums
    result = sum_cubes - sum_natural
    return result

# Check function to verify the correctness of the solution
def check():
    assert difference(3) == 30
    assert difference(5) == 210
    assert difference(2) == 6
    print("All tests passed!")

check()
