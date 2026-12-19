def index_multiplication(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        new_tuple = tuple(t1[i] * t2[i] for i in range(len(t1)))
        result.append(new_tuple)
    return tuple(result)
