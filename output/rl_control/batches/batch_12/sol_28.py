def extract_quotation(s):
    result = []
    quote_count = 0
    start = 0
    for i in range(len(s)):
        if s[i] == '"':
            quote_count += 1
            if quote_count % 2 == 1:
                start = i
            elif quote_count % 2 == 0:
                result.append(s[start:i+1])
    return result
