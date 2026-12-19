def index_multiplication(tup1, tup2):
    result = []
    for t1, t2 in zip(tup1, tup2):
        sub_result = []
        for e1, e2 in zip(t1, t2):
            sub_result.append(e1 * e2)
        result.append(tuple(sub_result))
    return tuple(result)
