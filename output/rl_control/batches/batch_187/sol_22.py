def highest_Power_of_2(n):
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_function():
    assert highest_Power_of_2(10) == 8, "Test case 1 failed"
    assert highest_Power_of_2(19) == 16, "Test case 2 failed"
    assert highest_Power_of_2(32) == 32, "Test case 3 failed"
    print("All test cases passed!")

check_function()
