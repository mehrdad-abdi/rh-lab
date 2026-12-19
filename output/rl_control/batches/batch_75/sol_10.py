import math

def perfect_squares(start, end):
    result = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        if start <= num * num <= end:
            result.append(num * num)
    return result

# Check function to verify the correctness of the solution
def check_solution():
    assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
    assert perfect_squares(50, 100) == [64, 81, 100]
    assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
    print("All tests passed!")

check_solution()
