def sum(num1, num2):
    common_divisors = []
    min_num = min(num1, num2)
    for i in range(1, min_num + 1):
        if num1 % i == 0 and num2 % i == 0:
            common_divisors.append(i)
    return sum(common_divisors)
