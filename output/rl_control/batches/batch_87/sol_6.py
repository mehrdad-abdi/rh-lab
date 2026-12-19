def perfect_squares(start, end):
    perfect_squares_list = []
    for num in range(start, end + 1):
        root = int(num ** 0.5)
        if root * root == num:
            perfect_squares_list.append(num)
    return perfect_squares_list

# Test cases
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
