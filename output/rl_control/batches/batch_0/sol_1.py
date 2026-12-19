def sum(num1, num2):
    # find divisors of num1
    divisors_num1 = [i for i in range(1, num1+1) if num1 % i == 0]
    # find divisors of num2
    divisors_num2 = [i for i in range(1, num2+1) if num2 % i == 0]
    # find common divisors
    common_divisors = [i for i in divisors_num1 if i in divisors_num2]
    # return sum of common divisors
    return sum(common_divisors)
