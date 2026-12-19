def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        product = []
        for j in range(len(tup1[i])):
            product.append(tup1[i][j] * tup2[i][j])
        result.append(tuple(product))
    return tuple(result)
