def index_multiplication(tup1, tup2):
    result = []
    for i in range(len(tup1)):
        sub_result = tuple(a * b for a, b in zip(tup1[i], tup2[i]))
        result.append(sub_result)
    return tuple(result)
