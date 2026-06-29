import anthropic
from dotenv import load_dotenv
import os 

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

bug_info = """
API: PUT /users/9999
Body: {"name": "Test"}
Kết quả thực tế: 500 Server Error
Kết quả mong đợi: 404 Not Found
"""
message = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1000,
    messages=[{
        "role":"user",
        "content": f"""Viết bug report chuyên nghiệp cho bug này:
        {bug_info}
Gồm các phần:
1. Tiêu đề bug
2. Mô tả
3. Bước tái hiện
4. Kết quả thực tế
5. Kết quả mong đợi
6. Mức độ nghiêm trọng
7. Đề xuất fix
Viết bằng tiếng Việt, chuyên nghiệp!"""
    }]
)
print(message.content[0].text)