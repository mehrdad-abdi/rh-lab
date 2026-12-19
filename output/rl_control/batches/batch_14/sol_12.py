def max_difference(list1):
    list1.sort()
    max_diff = 0
    for i in range(1, len(list1)):
        if list1[i][0] - list1[i-1][1] > max_diff:
            max_diff = list1[i][0] - list1[i-1][1]
    return max_diff
