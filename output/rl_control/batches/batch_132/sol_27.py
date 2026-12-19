def perfect_squares(start, end):
    perfect_squares_list = []
    for num in range(start, end + 1):
        if num ** 0.5 == int(num ** 0.5):
            perfect_squares_list.append(num)
    return perfect_squares_list

# Check function to verify the correctness of the solution
def check_function():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25], "Test case 1 failed"
    assert perfect_squares(50, 100) == [64, 81, 100], "Test case 2 failed"
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196], "Test case 3 failed"
    print("All test cases passed!")

check_function()
