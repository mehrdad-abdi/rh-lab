def sum_of_digits(lst):
    def sum_of_digits_in_number(n):
        if n == 0:
            return 0
        return n % 10 + sum_of_digits_in_number(n // 10)
    
    return [sum_of_digits_in_number(num) for num in lst]
