def extract_quotation(text):
    return [q[1:-1] for q in text.split('"') if q.strip()]
