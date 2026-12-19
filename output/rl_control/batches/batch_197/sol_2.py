def highest_Power_of_2(n):
    power = 0
    while (1 << power) <= n:
        power += 1
    return (1 << (power - 1))

# Check function to verify the correctness of the solution
def check_solution():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    print("All test cases passed!")

check_solution()
