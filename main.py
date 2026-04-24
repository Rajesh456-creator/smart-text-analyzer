from collections import Counter

def analyze_text(text):
    words = text.split()
    sentences = text.split('.')
    
    word_count = len(words)
    sentence_count = len(sentences) - 1

    # Top 5 words
    word_freq = Counter(words)
    top_words = word_freq.most_common(5)

    # Basic sentiment
    positive_words = ['good', 'happy', 'great', 'excellent', 'awesome']
    negative_words = ['bad', 'sad', 'worst', 'angry', 'poor']

    score = 0
    for word in words:
        if word.lower() in positive_words:
            score += 1
        elif word.lower() in negative_words:
            score -= 1

    sentiment = "Positive 😊" if score > 0 else "Negative 😞" if score < 0 else "Neutral 😐"

    return {
        "Word Count": word_count,
        "Sentence Count": sentence_count,
        "Top Words": top_words,
        "Sentiment": sentiment
    }

if __name__ == "__main__":
    text = input("Enter your text: ")
    result = analyze_text(text)

    print("\n--- Analysis Result ---")
    for key, value in result.items():
        print(f"{key}: {value}")
