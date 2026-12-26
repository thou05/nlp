"""
import nltk # type: ignore
nltk.download('punkt')
nltk.download('punkt_tab')
"""
from sumy.parsers.plaintext import PlaintextParser # type: ignore
from sumy.nlp.tokenizers import Tokenizer # type: ignore
from sumy.summarizers.lsa import LsaSummarizer # type: ignore

# Văn bản cần tóm tắt
text = """
Natural language processing (NLP) is a sub-field of artificial intelligence (AI) that is focused on enabling computers to understand and process human languages, enabling the development of technologies such as speech recognition, machine translation, and natural language understanding. The field of NLP is relatively new and has gained significant attention in recent years due to advancements in machine learning, particularly deep learning. This has resulted in the development of algorithms that can process large amounts of text data and perform complex tasks such as sentiment analysis, named entity recognition, and language generation. However, NLP is still a challenging field due to the complexity and ambiguity of human language. Current models often struggle to accurately understand context, sarcasm, and idiomatic expressions. Despite these challenges, NLP is a rapidly evolving field with enormous potential for impact in areas such as healthcare, finance, and customer service.
"""

# Chuẩn bị parser và tokenizer
parser = PlaintextParser.from_string(text, Tokenizer("english"))

# Tạo bộ tóm tắt sử dụng thuật toán TextRank
summarizer = LsaSummarizer()

# Tóm tắt văn bản với số câu muốn lấy
summary = summarizer(parser.document, 2)  # Tóm tắt với 2 câu

# In ra kết quả tóm tắt
for sentence in summary:
    print(sentence)
