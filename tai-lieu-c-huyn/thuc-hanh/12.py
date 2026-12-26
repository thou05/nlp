import nltk
from collections import Counter
from nltk.util import ngrams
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

def calculate_sentence_probability(ngrams_list, ngram_probabilities):
    # Tính xác suất của cả câu dựa trên các n-grams
    sentence_probability = 1.0
    for ngram in ngrams_list:
        sentence_probability *= ngram_probabilities.get(ngram, 0)  # Nếu không tìm thấy n-gram thì xác suất là 0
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
    bigram_sentence_probability = calculate_sentence_probability(bigrams, bigram_probabilities)
    
    # Tính xác suất cho cả câu dựa trên trigram
    trigram_sentence_probability = calculate_sentence_probability(trigrams, trigram_probabilities)
    
    # In kết quả
    print("Tokens:", tokens)
    print("\nBigrams:", bigrams)
    print("Bigram Probabilities:", bigram_probabilities)
    print("Sentence Probability based on Bigrams:", bigram_sentence_probability)
    
    print("\nTrigrams:", trigrams)
    print("Trigram Probabilities:", trigram_probabilities)
    print("Sentence Probability based on Trigrams:", trigram_sentence_probability)

# Câu ví dụ
sentence = "Học sinh học sinh học"
main(sentence)
