def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        row_result = []
        for j in range(len(tuple1[i])):
            row_result.append(tuple1[i][j] * tuple2[i][j])
        result.append(tuple(row_result))
    return tuple(result)
