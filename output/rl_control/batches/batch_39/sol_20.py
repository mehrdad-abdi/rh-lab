def sum_of_digits(lst):
    def sum_of_digits_helper(n):
        if n == 0:
            return 0
        else:
            return n % 10 + sum_of_digits_helper(n // 10)
    
    return sum(sum_of_digits_helper(x) for x in lst)
