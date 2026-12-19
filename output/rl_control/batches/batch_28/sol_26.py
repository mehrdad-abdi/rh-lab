def next_Perfect_Square(n):
    root = int(n ** 0.5)
    if root * root == n:
        return root * root + 1
    else:
        return (root + 1) ** 2
