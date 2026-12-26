---
aliases:
created: 202609080726
modified: 202609090154
tags:
---

- Thực tế dùng log thay nhân 
	- nhanh hơn
	- tránh kq 0



đánh giá mô hình ngôn ngữ


các pp đánh giá LM
- đánh giá ngoài - extrinsic evaluation
	- là việc đo lường hiệu năng của mô hình thông qua 1 ứng dụng thực tế đầu cuối
	- hiệu năng được quyết định bởi độ chính xác của ứng dụng khi tích hợp mô hình ngôn ngữ

- đánh giá trong - Intrinsic Evaluation
	- sd độ đo perplexity trực tiếp trên tập test mà k cần tích hợp vào 1 ứng dụng ớn
	- đánh giá xấp xỉ nhanh


![[buoi5-20260908-sosanhppdanhgialm.png]]



xây dựng bộ dữ liệu đánh giá ground truth -> mới đánh giá đc những ứng dụng về mô hình ngôn ngữ


shannon game
mô hình tốt sẽ gán xác suất cao cho từ thường xuyên xuất hiện ở vị trí dự đoán

 
#### độ đo - perplexity
mô hình tốt nhất là mô hình dự đoán từ chưa biết tốt nhất - cho xác suất câu đúng cao nhất P(W)

với 1 chuỗi văn bản test, độ đo PP(W) là nghịch đảo xác suất trên tập test, chuẩn hóa theo số từ = 

thường dùng bgram

perplexity càng nhỏ -> mô hình càng tốt


về mặt bản chất khoa học
- perplexity chính là hệ số rẽ nhánh branching factor của ngôn ngữ tại mỗi bước dự đoán
- chỉ số perplexity càng nhỏ chứng tỏ mô hình càng ít phân vân, dự đoán càng tự tin và có độ chính xác học thuật cao hơn


> [!note]
> ý tưởng của perplexity là đoán những từ tiếp theo có thể xảy ra
> trường hợp từ tiếp theo được đoán tức rẽ nhánh càng ít thì model càng tốt


>[!note]
>N: tổng các từ được dự đoán sau từ xuất phát
>ví dụ \<s\> Thảo xinh gái \</s\>
>-> N = Thảo + xinh + gái + \</s\> = 4


> [!note]
> mô hình ngôn ngữ bản chất nó là tính xác suất


> [!note]
> "Là phân bố xác suất trên các tập văn bản. Cho biết xác suất của 1 câu (hoặc 1 cụm từ) thuộc 1 ngôn ngữ là bao nhiêu"  
> Lý thuyết là như này
> nhưng theo mình hiểu đơn giản lại
> tức là
> sẽ tính xác suất xuất hiện của 1 câu có ý nghĩa trong 1 ngôn ngữ

> [!note]
> Mô hình ngôn ngữ (Language Model) là một mô hình xác suất được huấn luyện trên dữ liệu văn bản, dùng để ước lượng xác suất của token tiếp theo dựa trên các token/ngữ cảnh đã có.



-----
## References