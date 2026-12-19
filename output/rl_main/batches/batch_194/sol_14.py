def count_reverse_pairs(str_list):
    count = 0
    n = len(str_list)
    for i in range(n):
        for j in range(i + 1, n):
            if str_list[i] == str_list[j][::-1]:
                count += 1
    return count
