def comb_sort(numbers):
    gap = len(numbers)
    shrink_factor = 1.3
    while gap > 1:
        gap = int(gap / shrink_factor)
        for i in range(0, len(numbers) - gap):
            if numbers[i] > numbers[i + gap]:
                numbers[i], numbers[i + gap] = numbers[i + gap], numbers[i]
    return numbers
