---
aliases:
created: 202609241023
modified: 202609241041
tags:
---

Tạo ra ngôn ngữ hình thức để chặt chẽ, tránh sự nhập nhằng

văn phạm hình thức là thiết bị tự động để sinh ra ngôn ngữ hình thức (kiểu compiler)

zigma: từ điển chứa các ký hiệu kết thúc, dc biểu diễn bởi chữ cái viết thường hoặc chữ số
delta: từ điển hỗ trợ gồm các chữ cái viết hoa, chứa ký hiệu k kết thúc
V: zigma hợp delta
I: ký tự khởi đầu, thuộc delta tức chữ viết hoa
R: tập cac quy tắc có dạng alpha -> beta (alpha kéo theo beta)


dẫn xuất đầy đủ là bắt đầu từ I và kết thúc chỉ được chứa chữ cái thường


chomsky: chia 4 loại để xem dùng văn phạm nào và văn phạm nào ứng dụng nhiều nhất
- nhóm 0: thằng cha, rộng nhất, quy tắc lỏng lẻo
- các nhóm sau quy tắc chặt dần -> chặt ở tập R

ứng dụng nhiều ở nhóm 2 và 3

V+ : lẫn lộn cả hoa và thường
V* : cả hoa thường và có cả xâu rỗng

> [!note]
> được 1 điểm khá nữa

định nghĩa 7: thêm độ dài của vế trái nhỏ hơn hoặc bằng vế phải  -> cảm ngữ cảnh (nhóm 1)

định nghĩa 8: vế trái chỉ được hoa, vế phải có thể cả hoa thường rỗng, vế trái độ dài nhỏ hơn bằng vế phải  -> phi ngữ cảnh (nhóm 2)

định nghĩa 9 (chính quy - nhóm 3) : 
- vế trái chỉ đc 1 chữ hoa
- vế phải được
	- 2 ký tự 1 hoa 1 thường,
	- hoặc 1 ký tự thì là 1 thường
- chỉ được 1 trong 2 dạng: A->aB, A-> a hoặc A -> BA, A->a





-----
## References