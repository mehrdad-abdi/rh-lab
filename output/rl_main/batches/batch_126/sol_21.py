def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        sublist_result = []
        for j in range(len(tup1[i])):
            sublist_result.append(tup1[i][j] * tup2[i][j])
        result.append(tuple(sublist_result))
    return tuple(result)
