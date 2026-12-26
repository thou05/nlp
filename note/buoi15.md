---
aliases:
created: 202610290954
modified: 202610291016
tags:
---

# phân tích cú pháp


cây cú pháp thành phần

cây cú pháp phụ thuộc


từ kết thúc là kí tự viết thường -> tập V


CFG và automat hữu hạn


### các hướng tiếp cận phân tishc cú pháp đơn giản
- phân tích từ trên xuống  - top down parsing -LL parser
	- không bao giwof xây dựng các cây con k thể nối với gốc S
	- nhược điểm: dễ vướng vào vòng lặp vô tận nếu đệ quy trái
- phân tích từ dưới lên - bottom up parsing - LR parser
	- k bị ảnh hưởng bởi đệ quy trái
	- nhược điểm: dễ sinh nhiều cây con vô nghĩa k thể kết nối thành câu hoàn chỉnh

học phần này giới thiệu về bottom up

-> thuật toán CYK

### thuật toán CYK
- điều kiện bắt buộc để CYK có thể vận hành: vặn phạm CFG phải được biến đổi về dạnh chuẩn chomsky
- dạng chuẩn chomsky
	- mội luật trong vặn phạm chỉ có 2 dạng: A -> BC hoặc A -> a

văn phạm phi ngữ cảnh
- trái chỉ đc phép viết hoa
- phải có thể lẫn lộn
- độ dài trái phải nhỏ hơn phải


câu 1 mô hình tính xác suát
câu 2 tách từ
câu 3 gán nhãn từ loại
câu 4 văn phạm gì ngôn ngữ sinh ra
câu 5 thuật toán CKY tìm cây cú pháp



-----
## References