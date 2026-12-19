def extract_index_list(l1, l2, l3):
    result = []
    for index in range(len(l1)):
        if l1[index] == l2[index] == l3[index]:
            result.append(l1[index])
    return result
