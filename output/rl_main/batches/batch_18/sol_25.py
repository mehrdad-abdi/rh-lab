def count_reverse_pairs(s_list):
    count = 0
    for i in range(len(s_list)):
        for j in range(i + 1, len(s_list)):
            if s_list[i] == s_list[j][::-1]:
                count += 1
    return count
