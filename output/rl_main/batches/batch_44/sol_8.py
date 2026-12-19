def index_multiplication(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        sub_result = []
        for i in range(len(t1)):
            sub_result.append(t1[i] * t2[i])
        result.append(tuple(sub_result))
    return tuple(result)
