# API Testing Project 🚀

## Giới thiệu
Dự án test tự động API sử dụng Python, pytest, và AI.

## Công nghệ sử dụng
- Python 3.11
- pytest
- requests
- Allure Report
- GitHub Actions CI/CD
- Claude AI API

## Cấu trúc project
- tests/test_users.py
- .github/workflows/test.yml
- conftest.py
- requirements.txt
- bug_report.py

## Cách chạy
pip install -r requirements.txt
python -m pytest tests/ -v

## Kết quả
- 15 test case
- Happy path + Negative + Edge case
- CI/CD tự động
- AI sinh test case và viết bug report
