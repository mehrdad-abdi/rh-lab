def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        new_tuple = []
        for j in range(len(tup1[i])):
            new_tuple.append(tup1[i][j] * tup2[i][j])
        result.append(tuple(new_tuple))
    return tuple(result)
