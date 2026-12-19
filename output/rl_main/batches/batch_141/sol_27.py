def highest_Power_of_2(n):
    power = 0
    current_power = 1
    while current_power <= n:
        power = current_power
        current_power *= 2
    return power
