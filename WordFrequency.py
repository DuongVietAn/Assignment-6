def analyze_text(text):
    words = text.lower().split()
    total_count = len(words)

    # Count frequencies
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    # Sort by frequency and get top 5
    sorted_words = sorted(freq.items(), key=lambda item: item[1], reverse=True)
    top_5 = sorted_words[:5]

    # Calculate proportion
    top_5_sum = sum(count for word, count in top_5)
    proportion = (top_5_sum / total_count) * 100 if total_count > 0 else 0

    print(f"Top 5: {dict(top_5)}")
    print(f"Total number of words: {total_count}")
    print(f"Proportion of 5 most common words: {top_5_sum} / {total_count} = {proportion:.2f}%")


# Example usage:
sample_text = "the world is mine the world is yours the world is ours out there"
analyze_text(sample_text)