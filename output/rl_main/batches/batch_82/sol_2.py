def count_reverse_pairs(strings):
    count = 0
    n = len(strings)
    for i in range(n):
        for j in range(i + 1, n):
            if strings[i][::-1] == strings[j]:
                count += 1
    return count
