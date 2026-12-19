def zero_count(numbers):
    return sum(1 for x in numbers if x == 0) / len(numbers)
