import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from tensorflow import keras # type: ignore
from tensorflow.keras import layers # type: ignore
from tensorflow.keras.preprocessing.text import Tokenizer # type: ignore
from tensorflow.keras.preprocessing.sequence import pad_sequences # type: ignore

# 1. Đọc dữ liệu từ tệp
with open('vietnamese_texts.txt', 'r', encoding='utf-8') as f:
    texts = f.readlines()

# 2. Tiền xử lý dữ liệu (làm sạch, loại bỏ khoảng trắng)
texts = [text.strip() for text in texts if text.strip()]

# 3. Tạo dữ liệu mẫu (có thể tạo dữ liệu lỗi chính tả cho mỗi câu)
# Ở đây, giả định rằng chúng ta chỉ đơn giản là lấy một số từ ngẫu nhiên và thay thế chúng.
# Thay thế các từ cho ví dụ (bạn cần phương pháp thực tế hơn để tạo lỗi chính tả)
mistakes = [text.replace("là", "la") for text in texts[:1000]]  # Giả sử tạo lỗi chính tả cho 1000 câu đầu tiên
texts_sample = texts[:1000]  # Lấy 1000 câu đúng

# 4. Chia dữ liệu thành tập huấn luyện và kiểm tra
X = mistakes  # Dữ liệu đầu vào (có lỗi)
y = texts_sample  # Dữ liệu đầu ra (đúng chính tả)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Chuyển đổi văn bản thành số
tokenizer = Tokenizer()
tokenizer.fit_on_texts(X_train + y_train)

# Chuyển đổi văn bản thành chuỗi số
X_train_seq = tokenizer.texts_to_sequences(X_train)
y_train_seq = tokenizer.texts_to_sequences(y_train)
X_test_seq = tokenizer.texts_to_sequences(X_test)
y_test_seq = tokenizer.texts_to_sequences(y_test)

# Đệm các chuỗi để chúng có cùng chiều dài
max_length = max(max(len(x) for x in X_train_seq), max(len(y) for y in y_train_seq))
X_train_pad = pad_sequences(X_train_seq, maxlen=max_length, padding='post')
y_train_pad = pad_sequences(y_train_seq, maxlen=max_length, padding='post')
X_test_pad = pad_sequences(X_test_seq, maxlen=max_length, padding='post')
y_test_pad = pad_sequences(y_test_seq, maxlen=max_length, padding='post')

# 6. Xây dựng mô hình Bidirectional LSTM với Attention
def create_model(vocab_size, max_length):
    inputs = layers.Input(shape=(max_length,))
    embedding = layers.Embedding(input_dim=vocab_size, output_dim=64, input_length=max_length)(inputs)
    lstm_out = layers.Bidirectional(layers.LSTM(64, return_sequences=True))(embedding)
    
    # Attention layer
    attention = layers.Attention()([lstm_out, lstm_out])
    flatten = layers.Flatten()(attention)
    outputs = layers.Dense(vocab_size, activation='softmax')(flatten)

    model = keras.Model(inputs, outputs)
    return model

vocab_size = len(tokenizer.word_index) + 1
model = create_model(vocab_size, max_length)
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# 7. Huấn luyện mô hình
model.fit(X_train_pad, np.expand_dims(y_train_pad, -1), epochs=10, batch_size=32, validation_data=(X_test_pad, np.expand_dims(y_test_pad, -1)))

# 8. Đánh giá mô hình
loss, accuracy = model.evaluate(X_test_pad, np.expand_dims(y_test_pad, -1))
print(f'Model Loss: {loss}, Model Accuracy: {accuracy}')

# 9. Hàm dự đoán và sửa lỗi chính tả
def predict_correction(model, tokenizer, input_text, max_length):
    # Tiền xử lý văn bản đầu vào
    input_seq = tokenizer.texts_to_sequences([input_text])
    input_pad = pad_sequences(input_seq, maxlen=max_length, padding='post')
    
    # Dự đoán kết quả
    prediction = model.predict(input_pad)
    
    # Chuyển đổi dự đoán từ số về văn bản
    predicted_indices = np.argmax(prediction, axis=-1)[0]  # Lấy chỉ số từ dự đoán
    predicted_words = [tokenizer.index_word[idx] for idx in predicted_indices if idx > 0]  # Chỉ lấy từ không phải padding

    # Kết hợp các từ thành văn bản
    corrected_text = ' '.join(predicted_words)
    return corrected_text

# 10. Nhập văn bản có lỗi từ người dùng
input_text = input("Nhập văn bản có lỗi chính tả: ")

# Sử dụng hàm predict_correction để sửa lỗi
corrected_text = predict_correction(model, tokenizer, input_text, max_length)

# Hiển thị kết quả
print("Văn bản có lỗi: ", input_text)
print("Văn bản đã sửa: ", corrected_text)
