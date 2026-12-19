def extract_values(s):
    return [s[i+1:j] for i, c in enumerate(s) if c == '"' and (i == 0 or s[i-1] != '\\') and (j == len(s)-1 or s[j+1] != '"')]
