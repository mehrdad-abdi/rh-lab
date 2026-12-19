def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        product = [tup1[i][j] * tup2[i][j] for j in range(len(tup1[0]))]
        result.append(tuple(product))
    return tuple(result)
