def index_multiplication(tuple1, tuple2):
    result = []
    for sub_tuple1, sub_tuple2 in zip(tuple1, tuple2):
        temp = tuple(a*b for a, b in zip(sub_tuple1, sub_tuple2))
        result.append(temp)
    return tuple(result)
