def perfect_squares(a, b):
    result = []
    for num in range(a, b + 1):
        root = int(num ** 0.5)
        if root * root == num:
            result.append(num)
    return result
