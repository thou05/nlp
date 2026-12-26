import wikipediaapi # type: ignore

# Khởi tạo Wikipedia API với user agent
wiki_wiki = wikipediaapi.Wikipedia(
    language='vi',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent="MyUserAgent/1.0 (https://example.com)"  # Chỉnh sửa dòng này
)

# Hàm lấy văn bản từ một trang
def get_wiki_text(page_title):
    page = wiki_wiki.page(page_title)
    if page.exists():
        return page.text
    else:
        return None

# Danh sách các tiêu đề trang Wikipedia mà bạn muốn lấy dữ liệu
titles = [
    'Việt_Nam',
    'Hà_Nội',
    'Hồ_Chí_Minh',
    'Thành_Phố_Hồ_Chí_Minh',
    'Nguyễn_Thế_Khoa',
    'Công_Nghệ_Thông_Tin',
    'Giáo_Dục_Việt_Nam',
    'Du_Lịch_Việt_Nam',
    'Văn_Hóa_Việt_Nam',
    'Ngôn_Ngữ_Việt_Nam'
]

# Lưu văn bản vào danh sách
texts = []
for title in titles:
    text = get_wiki_text(title)
    if text:
        texts.append(text)

# Kiểm tra số lượng văn bản đã lấy được
print(f'Số lượng văn bản lấy được: {len(texts)}')

# Lưu văn bản vào tệp tin
with open('vietnamese_texts.txt', 'w', encoding='utf-8') as f:
    for text in texts:
        f.write(text + '\n\n')

import os

# In ra thư mục làm việc hiện tại
print("Thư mục làm việc hiện tại:", os.getcwd())

