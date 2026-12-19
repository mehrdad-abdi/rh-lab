def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        if int(num**0.5)**2 == num:
            squares.append(num)
    return squares

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1,30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50,100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100,200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

check_solution()
