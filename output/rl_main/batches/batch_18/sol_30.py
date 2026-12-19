def count_reverse_pairs(string_list):
    count = 0
    length = len(string_list)
    for i in range(length):
        for j in range(i+1, length):
            if string_list[i] == string_list[j][::-1]:
                count += 1
    return count
