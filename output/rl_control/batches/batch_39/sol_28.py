def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        result.append(tuple(map(lambda x, y: x * y, tuple1[i], tuple2[i])))
    return tuple(result)
