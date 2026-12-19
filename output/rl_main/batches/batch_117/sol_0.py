def index_multiplication(tup1, tup2):
    result = []
    for t1, t2 in zip(tup1, tup2):
        temp = []
        for i in range(len(t1)):
            temp.append(t1[i] * t2[i])
        result.append(tuple(temp))
    return tuple(result)
