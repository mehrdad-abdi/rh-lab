def is_Diff(n):
    # Split the number into two parts
    part1 = n // 100
    part2 = n % 100
    # Calculate the difference between the two parts
    diff = part1 - part2
    # Check if the difference is divisible by 11
    return diff % 11 == 0
