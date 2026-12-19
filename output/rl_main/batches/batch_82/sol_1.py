def count_reverse_pairs(lst):
    count = 0
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i][::-1] == lst[j]:
                count += 1
    return count
