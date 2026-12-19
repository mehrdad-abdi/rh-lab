def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        result.append(tuple(element1 * element2 for element1, element2 in zip(tup1[i], tup2[i])))
    return tuple(result)
