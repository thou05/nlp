from pyvi import ViTokenizer, ViPosTagger
import subprocess

# Đọc dữ liệu từ file input.txt và ground_truth.txt
with open("input.txt", "r", encoding="utf-8") as f:
    text_samples = [line.strip() for line in f.readlines()]

with open("ground_truth.txt", "r", encoding="utf-8") as f:
    ground_truth = [line.strip() for line in f.readlines()]

# Hàm tách từ và gán nhãn từ loại với Pyvi
def pyvi_tokenize_and_pos(sentence):
    tokens = ViTokenizer.tokenize(sentence)
    tokens_with_pos = ViPosTagger.postagging(sentence)
    return tokens, tokens_with_pos

# Hàm tính độ chính xác cho tách từ
def calculate_accuracy(tokens_tool, ground_truth):
    tokens_tool_split = tokens_tool.replace("_", "/").split()
    ground_truth_split = ground_truth.split()
    correct = sum(1 for t, g in zip(tokens_tool_split, ground_truth_split) if t == g)
    return correct / len(ground_truth_split)

# Chạy và so sánh độ chính xác của từng công cụ
for i, sentence in enumerate(text_samples):
    print("Original Sentence:", sentence)
    print("Ground Truth:", ground_truth[i])

    # Pyvi
    tokens_pyvi, pos_pyvi = pyvi_tokenize_and_pos(sentence)
    accuracy_pyvi = calculate_accuracy(tokens_pyvi, ground_truth[i])
    print("\nPyvi Tach tu:", tokens_pyvi)
    print("\nPyvi gán nhãn:", pos_pyvi)

    # JVnSegmenter + JVnTagger
    
    # VnTokenizer + POS from VnCoreNLP