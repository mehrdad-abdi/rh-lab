def extract_values(s):
    return [s[i+1:i+6] for i in range(len(s)) if s[i]=='"' and s[i+1]=='"']
