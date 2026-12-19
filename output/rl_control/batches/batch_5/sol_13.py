def sum_of_digits(numbers):
    def sum_of_digits_single(num):
        return sum(int(digit) for digit in str(abs(num)))
    
    return sum(sum_of_digits_single(number) for number in numbers)
