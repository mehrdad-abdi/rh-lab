def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        current_result = []
        for j in range(len(tuple1[i])):
            current_result.append(tuple1[i][j] * tuple2[i][j])
        result.append(tuple(current_result))
    return tuple(result)
