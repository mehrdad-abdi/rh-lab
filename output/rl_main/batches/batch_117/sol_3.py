def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        inner_list = []
        for j in range(len(tup1[i])):
            inner_list.append(tup1[i][j] * tup2[i][j])
        result.append(tuple(inner_list))
    return tuple(result)
