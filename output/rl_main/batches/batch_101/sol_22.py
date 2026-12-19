def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        pair = (tup1[i][0] * tup2[i][0], tup1[i][1] * tup2[i][1])
        result.append(pair)
    return tuple(result)
