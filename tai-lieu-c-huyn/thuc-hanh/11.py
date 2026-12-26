import nltk  # type: ignore
from collections import Counter
from nltk.util import ngrams # type: ignore
nltk.download('punkt')

def tokenize_sentence(sentence):
    # Tách câu thành các từ
    tokens = nltk.word_tokenize(sentence.lower())
    return tokens

def generate_ngrams(tokens, n):
    # Tạo n-grams
    return list(ngrams(tokens, n))

def calculate_ngram_probabilities(ngrams_list, token_count):
    # Tính xác suất của từng n-gram
    ngram_freq = Counter(ngrams_list)
    ngram_probabilities = {ngram: freq / token_count for ngram, freq in ngram_freq.items()}
    return ngram_probabilities

def calculate_sentence_probability(bigrams, bigram_probabilities):
    # Tính xác suất của cả câu dựa trên các bigrams
    sentence_probability = 1.0
    for bigram in bigrams:
        sentence_probability *= bigram_probabilities.get(bigram, 0)  # Nếu không tìm thấy bigram thì xác suất là 0
    return sentence_probability

def main(sentence):
    # Tokenize câu
    tokens = tokenize_sentence(sentence)
    
    # Số lượng từ trong câu
    token_count = len(tokens)
    
    # Sinh ra bigram và trigram
    bigrams = generate_ngrams(tokens, 2)
    trigrams = generate_ngrams(tokens, 3)
    
    # Tính xác suất cho bigram và trigram
    bigram_probabilities = calculate_ngram_probabilities(bigrams, token_count - 1)
    trigram_probabilities = calculate_ngram_probabilities(trigrams, token_count - 2)
    
    # Tính xác suất cho cả câu dựa trên bigram
    sentence_probability = calculate_sentence_probability(bigrams, bigram_probabilities)
    
    # In kết quả
    print("Bigrams:", bigrams)
    print("Bigram Probabilities:", bigram_probabilities)
    print("\nTrigrams:", trigrams)
    print("Trigram Probabilities:", trigram_probabilities)
    print("\nSentence Probability based on Bigrams:", sentence_probability)

# Câu ví dụ
sentence = "Học sinh học sinh học"
main(sentence)
