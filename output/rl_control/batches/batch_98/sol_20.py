def extract_index_list(list1, list2, list3):
    result = []
    for index in range(min(len(list1), len(list2), len(list3))):
        if list1[index] == list2[index] == list3[index]:
            result.append(list1[index])
    return result
