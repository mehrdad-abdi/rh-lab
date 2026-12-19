def highest_Power_of_2(n):
    power = 0
    while (1 << power) <= n:
        power += 1
    return (1 << (power - 1))

# Test cases
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
