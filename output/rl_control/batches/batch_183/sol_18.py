import math

def perfect_squares(a, b):
    squares = []
    for num in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = num * num
        if square >= a and square <= b:
            squares.append(square)
    return squares

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50, 100) == [64, 81, 100]
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
    print("All test cases passed.")

check_solution()
