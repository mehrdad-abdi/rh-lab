def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        root = int(num ** 0.5)
        if root * root == num:
            result.append(num)
    return result
