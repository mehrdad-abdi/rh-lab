def catalan_number(n):
    if n == 0:
        return 1
    count = 0
    for i in range(n):
        count += catalan_number(i) * catalan_number(n - i - 1)
    return count

# Check function to verify the correctness of the solution
def check_catalan_numbers():
    assert catalan_number(10) == 16796
    assert catalan_number(9) == 4862
    assert catalan_number(7) == 429
    print("All test cases passed!")

check_catalan_numbers()
