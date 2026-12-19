def perfect_squares(start, end):
    perfect_squares_list = []
    for num in range(start, end + 1):
        if num**0.5 == int(num**0.5):
            perfect_squares_list.append(num)
    return perfect_squares_list
