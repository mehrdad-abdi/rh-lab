def index_multiplication(tuple1, tuple2):
    result = []
    for tup1, tup2 in zip(tuple1, tuple2):
        temp = []
        for a, b in zip(tup1, tup2):
            temp.append(a * b)
        result.append(tuple(temp))
    return tuple(result)
