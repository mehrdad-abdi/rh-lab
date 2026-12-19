def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        pair1 = tup1[i]
        pair2 = tup2[i]
        new_pair = tuple(element1 * element2 for element1, element2 in zip(pair1, pair2))
        result.append(new_pair)
    return tuple(result)
