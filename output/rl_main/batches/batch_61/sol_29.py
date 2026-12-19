def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        row_result = tuple(a * b for a, b in zip(tuple1[i], tuple2[i]))
        result.append(row_result)
    return tuple(result)
