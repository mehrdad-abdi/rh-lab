def highest_Power_of_2(n):
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_function():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    assert highest_Power_of_2(64) == 64
    assert highest_Power_of_2(128) == 128
    assert highest_Power_of_2(256) == 256
    assert highest_Power_of_2(512) == 512
    assert highest_Power_of_2(1024) == 1024
    assert highest_Power_of_2(2048) == 2048
    assert highest_Power_of_2(4096) == 4096
    print("All test cases passed!")

# Run the check function
check_function()
