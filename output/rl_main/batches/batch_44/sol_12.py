def index_multiplication(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        sub_result = []
        for j in range(len(tuple1[i])):
            sub_result.append(tuple1[i][j] * tuple2[i][j])
        result.append(tuple(sub_result))
    return tuple(result)
