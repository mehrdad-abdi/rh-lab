def perfect_squares(min_num, max_num):
    squares = []
    for num in range(min_num, max_num + 1):
        if num**0.5 == int(num**0.5):
            squares.append(num)
    return squares

# Check function
assert perfect_squares(1, 30) == [1, 4, 9, 16, 25]
assert perfect_squares(50, 100) == [64, 81, 100]
assert perfect_squares(100, 200) == [100, 121, 144, 169, 196]
