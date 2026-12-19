def index_multiplication(tup1, tup2):
    result = tuple(tuple(a*b for a, b in zip(tup1[i], tup2[i])) for i in range(len(tup1)))
    return result
