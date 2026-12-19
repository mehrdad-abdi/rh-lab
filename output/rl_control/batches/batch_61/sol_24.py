def index_multiplication(tup1, tup2):
    result = tuple((tup1[i][0] * tup2[i][0], tup1[i][1] * tup2[i][1]) for i in range(len(tup1)))
    return result
