def perfect_squares(low, high):
    return [i*i for i in range(int(low**0.5)+1, int(high**0.5)+1)]
