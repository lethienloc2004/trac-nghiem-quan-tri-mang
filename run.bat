@echo off
chcp 65001 > nul
echo Đang khởi động Hệ Thống Thi Trắc Nghiệm Quản Trị Mạng...
python "%~dp0run_quiz.py"
pause
