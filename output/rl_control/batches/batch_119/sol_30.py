def sum(num1, num2):
    common_divisors = []
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            common_divisors.append(i)
    return sum(common_divisors)

# Check function to verify the correctness of the solution
def check():
    assert sum(10, 15) == 6
    assert sum(100, 150) == 93
    assert sum(4, 6) == 3
    print("All tests passed!")

check()
