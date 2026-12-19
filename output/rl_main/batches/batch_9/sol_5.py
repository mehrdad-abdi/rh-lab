def count_reverse_pairs(words):
    # Create a set of words to remove duplicates
    unique_words = set(words)
    # Use a dictionary to count the occurrences of each word
    word_count = {}
    for word in unique_words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    
    # Initialize the count of reverse pairs
    reverse_pairs_count = 0
    # Iterate over the word count dictionary
    for word, count in word_count.items():
        # Reverse the word
        reversed_word = word[::-1]
        # If the reversed word exists in the dictionary, increment the count
        if reversed_word in word_count:
            reverse_pairs_count += count * word_count[reversed_word]
    
    return reverse_pairs_count
