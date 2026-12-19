def text_match_wordz(text):
    import re
    pattern = r'\b\w*z\w*\b'
    return bool(re.search(pattern, text))
