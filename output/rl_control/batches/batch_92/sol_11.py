def count_divisors(num):
    count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            count += 1
            if i != num // i:
                count += 1
    return count % 2 == 0

# Check function to verify the correctness of the solution
def check():
    assert count_divisors(10) == True, "Test case 1 failed"
    assert count_divisors(100) == False, "Test case 2 failed"
    assert count_divisors(125) == True, "Test case 3 failed"
    print("All test cases passed!")

check()
