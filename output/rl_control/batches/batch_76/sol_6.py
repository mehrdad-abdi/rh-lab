def highest_Power_of_2(n):
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_highest_Power_of_2():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    assert highest_Power_of_2(1) == 1
    assert highest_Power_of_2(5) == 4
    print("All test cases passed!")

# Run the check function to verify the solution
check_highest_Power_of_2()
