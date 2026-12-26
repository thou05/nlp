import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk import pos_tag, ne_chunk
from nltk.tree import Tree

# Tải các tài nguyên cần thiết cho nltk (chỉ cần tải một lần)
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')

# Hàm để nhận diện và lấy các thực thể tên riêng liên tục``
def get_continuous_chunks(text):
    chunked = ne_chunk(pos_tag(word_tokenize(text)))
    continuous_chunk = []
    current_chunk = []
    for i in chunked:
        if isinstance(i, Tree):
            current_chunk.append(" ".join([token for token, pos in i.leaves()]))
        elif current_chunk:
            named_entity = " ".join(current_chunk)
            continuous_chunk.append(named_entity)
            current_chunk = []
    if current_chunk:
        named_entity = " ".join(current_chunk)
        continuous_chunk.append(named_entity)
    return continuous_chunk

# Đọc nội dung từ file "input.txt"
with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

# 1. Tách câu
sentences = sent_tokenize(text)
print("Sentences:")
for sentence in sentences:
    print(f"- {sentence}")
print("\n" + "="*50 + "\n")

# 2. Tách từ và hiển thị cả từ đơn và từ ghép
print("Tokenized Words (Single Words and Multi-word Entities):")
for sentence in sentences:
    words = word_tokenize(sentence)
    entities = get_continuous_chunks(sentence)
    
    # Kết hợp từ đơn và từ ghép
    combined_tokens = []
    entity_set = set(entities)
    skip_index = 0

    # Kiểm tra và thêm vào danh sách từ đơn hoặc từ ghép
    for i, word in enumerate(words):
        if skip_index > 0:
            skip_index -= 1
            continue

        potential_entity = []
        for j in range(i, len(words)):
            potential_entity.append(words[j])
            joined_entity = " ".join(potential_entity)
            if joined_entity in entity_set:
                combined_tokens.append(joined_entity)
                skip_index = len(potential_entity) - 1
                break
        else:
            combined_tokens.append(word)

    print(f"Tokens in sentence: {combined_tokens}")
print("\n" + "="*50 + "\n")

# 3. Tách từ và gán nhãn từ loại
print("Tokenized Words and POS Tags:")
for sentence in sentences:
    words = word_tokenize(sentence)  # Tách từ
    pos_tags = pos_tag(words)  # Gán nhãn từ loại
    for word, tag in pos_tags:
        print(f"{word:15} {tag}")
    print()  # Xuống dòng giữa các câu

print("="*50 + "\n")

# 4. Nhận dạng thực thể với ne_chunk của nltk
print("Named Entities :")
for sentence in sentences:
    words = word_tokenize(sentence)  # Tách từ
    pos_tags = pos_tag(words)        # Gán nhãn từ loại
    named_entities = ne_chunk(pos_tags)  # Nhận dạng thực thể
# Hàm để trích xuất các thực thể tên riêng từ cây chunked
    def extract_entities(tree):
        entities = []
        for subtree in tree:
            if isinstance(subtree, Tree):
                entity_name = " ".join([token for token, pos in subtree.leaves()])
                entity_type = subtree.label()
                entities.append((entity_name, entity_type))
        return entities

    # Lấy thực thể từ cây named_entities
    entities = extract_entities(named_entities)

    # In ra thực thể đã nhận diện
    for entity_name, entity_type in entities:
        print(f"{entity_name:25} {entity_type}")
    print()  # Xuống dòng giữa các câu