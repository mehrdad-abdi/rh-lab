def catalan_number(n):
    return int((1 / math.sqrt(5)) * ((1 + math.sqrt(5))**n - (1 - math.sqrt(5))**n) / 2)
