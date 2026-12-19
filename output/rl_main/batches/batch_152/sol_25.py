def count_reverse_pairs(words):
    count = 0
    n = len(words)
    for i in range(n):
        for j in range(i + 1, n):
            if words[i][::-1] == words[j]:
                count += 1
    return count
