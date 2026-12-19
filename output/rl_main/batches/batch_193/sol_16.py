def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        result.append(tuple(a * b for a, b in zip(tup1[i], tup2[i])))
    return tuple(result)
