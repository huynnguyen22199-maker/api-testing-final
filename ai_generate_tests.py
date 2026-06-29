import anthropic
from dotenv import load_dotenv
import os

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
api_docs = """
API: JSONPlaceholder Users
BASE URL: https://jsonplaceholder.typicode.com

Endpoints:
1. GET /users - Lấy danh sách tất cả user
2. GET /users/{id} - Lấy q user theo id (id từ 1-10)
3. POST /users - Tạo user mới
4. Put /users/{id} - Sửa user
5. DELETE /users/{id} - Xóa user
"""
message = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=2000,
    messages=[{
        "role": "user",
        "content": f"""Dựa vào API docs này:
        {api_docs}
Hãy sinh ra 15 test case quan trọng nhất gồm:
- Happy path (đúng)
- Negative test (sai)
- Edge case (biên)
Format mỗi test case:
- Tên test
- Loại (happy/negative/adge)
- Mô tả ngăn
- Kết quả mong đợi (status code)"""
    }]
)
print(message.content[0].text)