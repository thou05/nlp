---
aliases:
created: 202608271002
modified: 202608271121
tags:
---
### ngữ nghĩa - semantic 

vector hóa

word embbeding

## diễn ngôn - discoure
- xử lý quan hệ giữa nhiều câu/nhiều ý trong 1 văn bản, vượt ra ngoài phạm vi 1 câu lẻ

- xác định đại từ chỉ tới thực thể nào
- quan hệ mạch lạc (coherence relations): nguyên nhân - kết quả, tương phản, bổ sung giữa các câu

- công cụ tương ứng: coreference resolution systems, discoure parsers (RST-Rhetorical Structure Theory)


> [!note]
> LSTM - long short term memory - RNN
> còn 1 thằng nữa mới có thêm cơ chế chú ý


### ngữ dụng - pragmatic
- xử lý cách ngôn ngữ được sử dụng trong bối cảnh giao tiếp thực tế -> ý nghĩa 0 nằm trực tiếp trong câu chữ mà phụ thuộc vào tình huống, người nói, người nghe -> mức mục giao tiếp

-> đây là tầng khó nhất để mô hình hóa vì cần hiểu ý định (intent) thực sự đằng sau câu chữ - liên quan trực tiếp dến bài toán intent detection trong chatbot/trợ lý ảo



> [!note]
> mô hình multi-model



##### giải pháp
- các công cụ
	- tri thức về ngôn ngữ
	- tri thức về thế giới
	- cách kết hợp các tri thức
- giải pháp tiềm năng
	- các mô hình xác suất xây dựng từ dữ liệu   -> *vẫn đang hiệu quả*


>[!note]
>chat bot về luật
>-> phải có bộ đữ liệu chuẩn
>- bộ ground truth - bộ dữ liệu đánh giá



##### gán nhãn từ loại
##### phân tích cú pháp

```
đầu tiên: định nghĩa các nhãn cần cho bài toán
sau đó gán các nhãn vào câu 
```



# Mô hình ngôn ngữ
- là LM là 1 hàm phân bổ xác suất trên tập hợp mọi chuỗi từ có thể có của 1 ngôn ngữ



#### giả thuyết markov

trong 1 chuỗi văn bản, 1 từ chỉ phục thuộc vào n-1 từ đứng trước nó (mô hình n-gram)

n càng lớn mô hình ngôn ngữ càng tốt -> tuy nhiên tạo ra độ phức tạp mô hình cao hơn







-----
## References