def index_multiplication(tuple1, tuple2):
    result = []
    for index in range(len(tuple1)):
        result.append(tuple1[index][0] * tuple2[index][0], tuple1[index][1] * tuple2[index][1])
    return tuple(result)
