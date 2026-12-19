def index_multiplication(tup1, tup2):
    result = []
    for pair1, pair2 in zip(tup1, tup2):
        temp = []
        for i in range(len(pair1)):
            temp.append(pair1[i] * pair2[i])
        result.append(tuple(temp))
    return tuple(result)
