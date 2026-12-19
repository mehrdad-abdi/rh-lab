import math

def next_Perfect_Square(number):
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_solution():
    assert next_Perfect_Square(35) == 36
    assert next_Perfect_Square(6) == 9
    assert next_Perfect_Square(9) == 16
    assert next_Perfect_Square(10) == 16
    print("All tests passed!")

check_solution()
