def perfect_squares(start, end):
    perfect_squares_list = []
    for number in range(start, end + 1):
        if int(number**0.5)**2 == number:
            perfect_squares_list.append(number)
    return perfect_squares_list

# Test cases
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
