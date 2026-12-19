def odd_Equivalent(s, k):
    return sum(s[i] == s[(i + k) % len(s)] for i in range(len(s)))
