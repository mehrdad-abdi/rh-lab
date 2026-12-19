def max_sum(arr):
    increasing = [arr[0]]
    decreasing = [arr[-1]]
    max_inc = arr[0]
    max_dec = arr[-1]

    for num in arr[1:]:
        if num > max_inc:
            increasing.append(num)
            max_inc = num
        else:
            increasing.append(max_inc)

    for num in arr[::-1]:
        if num > max_dec:
            decreasing.append(num)
            max_dec = num
        else:
            decreasing.append(max_dec)

    max_sum = 0
    for i in range(len(arr)):
        max_sum = max(max_sum, increasing[i] + decreasing[-(i + 1)])

    return max_sum
