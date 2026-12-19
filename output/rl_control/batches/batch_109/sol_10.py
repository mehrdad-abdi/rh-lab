def perfect_squares(start, end):
    result = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        square = num ** 2
        if start <= square <= end:
            result.append(square)
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert perfect_squares(1,30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50,100) == [64, 81, 100]
    assert perfect_squares(100,200) == [100, 121, 144, 169, 196]
    print("All test cases passed.")

check_function()
