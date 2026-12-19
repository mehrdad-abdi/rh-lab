def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        product = tuple(a * b for a, b in zip(tup1[i], tup2[i]))
        result.append(product)
    return tuple(result)
