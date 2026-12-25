#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HỆ THỐNG THI TRẮC NGHIỆM TRÊN MÁY TÍNH - HỌC PHẦN: QUẢN TRỊ MẠNG
Chạy trực tiếp trong Terminal của Antigravity IDE
- Hỗ trợ chọn đề thi (Mỗi đề 60 câu, tự động đảo đáp án khi thi thật / đề ngẫu nhiên)
- Hiển thị đáp án đúng màu XANH LÁ CÂY (GREEN)
- Hỗ trợ xem sơ đồ/hình ảnh gốc
- Chấm điểm tự động thang 10 & xem lại câu sai
"""

import os
import sys
import copy
import json
import time
import random
import webbrowser

# Enable ANSI colors on Windows console
if os.name == 'nt':
    os.system('')

# ANSI Colors
class Colors:
    GREEN = '\033[92m'       # Đáp án đúng (Xanh lá cây)
    BG_GREEN = '\033[42m\033[30m' # Nền xanh lá chữ đen
    RED = '\033[91m'         # Đáp án sai (Đỏ)
    YELLOW = '\033[93m'      # Cảnh báo/Chú ý (Vàng)
    CYAN = '\033[96m'        # Tiêu đề/Thông tin (Xanh lam nhạt)
    BLUE = '\033[94m'        # Lựa chọn (Xanh dương)
    BOLD = '\033[1m'         # Chữ in đậm
    UNDERLINE = '\033[4m'    # Gạch chân
    RESET = '\033[0m'        # Reset màu

def get_base_dir():
    # If quiz_data.json exists in directory of __file__, use it
    d = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists(os.path.join(d, "quiz_data.json")):
        return d
    # Robust fallback to project directory
    default_dir = r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang"
    if os.path.exists(os.path.join(default_dir, "quiz_data.json")):
        return default_dir
    return d

def load_database():
    base_dir = get_base_dir()
    json_path = os.path.join(base_dir, "quiz_data.json")
    if not os.path.exists(json_path):
        print(f"{Colors.RED}Không tìm thấy file dữ liệu {json_path}!{Colors.RESET}")
        sys.exit(1)
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)

def shuffle_question_options(q):
    q_copy = copy.deepcopy(q)
    indices = list(range(len(q_copy["options"])))
    random.shuffle(indices)
    q_copy["options"] = [q_copy["options"][i] for i in indices]
    q_copy["answer"] = sorted(indices.index(a) for a in q_copy["answer"])
    return q_copy

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title="KỲ THI TRẮC NGHIỆM TRÊN MÁY TÍNH - MÔN QUẢN TRỊ MẠNG"):
    print(f"{Colors.CYAN}{Colors.BOLD}=" * 72)
    print(f"  🎓 {title}")
    print(f"  🌐 Web Localhost: http://localhost:8080  (Hoặc http://localhost)")
    print(f"=" * 72 + f"{Colors.RESET}\n")

def select_exam_set(questions):
    while True:
        clear_screen()
        print_header("HỌC PHẦN: QUẢN TRỊ MẠNG • CHỌN BỘ ĐỀ THI")
        print(f"{Colors.YELLOW}{Colors.BOLD}Vui lòng chọn bộ đề bạn muốn thực hiện (Mỗi đề 60 câu):{Colors.RESET}\n")
        print(f"  {Colors.BOLD}{Colors.GREEN}[W]{Colors.RESET} 🌐 {Colors.GREEN}{Colors.BOLD}MỞ PHÒNG THI WEB TRÊN TRÌNH DUYỆT (http://localhost:8080){Colors.RESET}")
        print(f"  {Colors.BOLD}{Colors.CYAN}[R]{Colors.RESET} 🎲 {Colors.CYAN}{Colors.BOLD}CHẾ ĐỘ THI NGẪU NHIÊN 60 CÂU (Bốc ngẫu nhiên từ 176 câu & Đảo đáp án){Colors.RESET}")
        print(f"  " + "-" * 68)
        print(f"  {Colors.BOLD}[1]{Colors.RESET} Đề số 01: Đại cương Mạng, IPv4 & Thiết bị cơ bản (Câu 01 -> Câu 60)")
        print(f"  {Colors.BOLD}[2]{Colors.RESET} Đề số 02: Thiết bị Cisco, CLI IOS & Định tuyến (Câu 61 -> Câu 120)")
        print(f"  {Colors.BOLD}[3]{Colors.RESET} Đề số 03: Cấu hình Thực tế, Frame Relay & VLAN (Câu 117 -> Câu 176)")
        print(f"  {Colors.BOLD}[4]{Colors.RESET} Đề số 04: Chuyên đề Thực tế & VLAN cuối (Câu 121 -> Câu 176, 56 câu)")
        print(f"  {Colors.BOLD}[5]{Colors.RESET} 📖 Toàn bộ ngân hàng (176 câu ôn tập toàn diện)")
        print(f"  {Colors.BOLD}[0]{Colors.RESET} Thoát chương trình\n")
        
        try:
            choice = input(f"{Colors.BOLD}Nhập lựa chọn của bạn [W, R hoặc 0-5]: {Colors.RESET}").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{Colors.CYAN}Cảm ơn bạn đã sử dụng hệ thống!{Colors.RESET}\n")
            sys.exit(0)
            
        if choice.lower() in ('w', 'web'):
            web_url = "http://localhost:8080"
            print(f"\n{Colors.GREEN}Đang mở trình duyệt tại: {web_url}...{Colors.RESET}")
            webbrowser.open(web_url)
            input(f"\nNhấn {Colors.BOLD}Enter{Colors.RESET} để quay lại menu...")
            continue
        elif choice.lower() in ('r', 'random'):
            shuffled = list(questions)
            random.shuffle(shuffled)
            selected = shuffled[:60]
            return selected, "🎲 Đề thi NGẪU NHIÊN 60 câu (Bốc từ ngân hàng 176 câu & Đảo đáp án)", True
        elif choice == '1':
            selected = [q for q in questions if 1 <= q['id'] <= 60]
            return selected, "Đề số 01: Đại cương Mạng, IPv4 & Thiết bị cơ bản (Câu 01 - 60)", False
        elif choice == '2':
            selected = [q for q in questions if 61 <= q['id'] <= 120]
            return selected, "Đề số 02: Thiết bị Cisco, CLI IOS & Định tuyến (Câu 61 - 120)", False
        elif choice == '3':
            selected = [q for q in questions if 117 <= q['id'] <= 176]
            return selected, "Đề số 03: Cấu hình Thực tế, Frame Relay & VLAN (Câu 117 - 176)", False
        elif choice == '4':
            selected = [q for q in questions if 121 <= q['id'] <= 176]
            return selected, "Đề số 04: Chuyên đề Thực tế & VLAN cuối (Câu 121 - 176)", False
        elif choice == '5':
            return list(questions), "Toàn bộ ngân hàng câu hỏi (176 câu)", False
        elif choice == '0':
            print(f"\n{Colors.CYAN}Cảm ơn bạn đã sử dụng hệ thống. Chúc bạn thi tốt!{Colors.RESET}\n")
            sys.exit(0)
        else:
            print(f"{Colors.RED}Lựa chọn không hợp lệ, vui lòng chọn W, R hoặc từ 0 đến 5!{Colors.RESET}")
            time.sleep(1)

def select_mode(is_random=False):
    print(f"\n{Colors.YELLOW}{Colors.BOLD}Chọn hình thức làm bài:{Colors.RESET}")
    print(f"  {Colors.BOLD}[1]{Colors.RESET} Chế độ Thi tính giờ (Tự động đảo đáp án, nộp bài chấm điểm)")
    print(f"  {Colors.BOLD}[2]{Colors.RESET} Chế độ Ôn luyện (Hiện đáp án đúng màu xanh lá & giải thích ngay sau mỗi câu)")
    while True:
        c = input(f"{Colors.BOLD}Chọn hình thức [1/2, mặc định 1]: {Colors.RESET}").strip()
        if c in ('', '1'):
            mode = 'exam'
            break
        elif c == '2':
            mode = 'practice'
            break
        print(f"{Colors.RED}Vui lòng nhập 1 hoặc 2!{Colors.RESET}")
        
    if is_random:
        do_shuffle_q = True
    else:
        shuffle_c = input(f"{Colors.BOLD}Bạn có muốn ĐẢO NGẪU NHIÊN thứ tự câu hỏi không? (y/N): {Colors.RESET}").strip().lower()
        do_shuffle_q = shuffle_c in ('y', 'yes')

    if mode == 'exam' or is_random:
        do_shuffle_options = True
        print(f"{Colors.CYAN}🔀 Chế độ Thi Thật / Đề Ngẫu Nhiên: Tự động đảo đáp án A, B, C, D.{Colors.RESET}")
    else:
        shuffle_opt_c = input(f"{Colors.BOLD}Bạn có muốn ĐẢO NGẪU NHIÊN các phương án A, B, C, D không? (Y/n): {Colors.RESET}").strip().lower()
        do_shuffle_options = shuffle_opt_c not in ('n', 'no')

    return mode, do_shuffle_q, do_shuffle_options

def parse_user_answer(user_input, num_options):
    letters = "ABCDEFGH"
    user_input = user_input.upper().replace(',', ' ').replace(';', ' ')
    tokens = user_input.split()
    indices = []
    for token in tokens:
        for char in token:
            if char in letters:
                idx = letters.index(char)
                if idx < num_options and idx not in indices:
                    indices.append(idx)
    indices.sort()
    return indices

def run_test(exam_questions, exam_title, mode, do_shuffle=False, do_shuffle_options=True):
    if do_shuffle_options:
        exam_questions = [shuffle_question_options(q) for q in exam_questions]
    else:
        exam_questions = [copy.deepcopy(q) for q in exam_questions]
    if do_shuffle:
        random.shuffle(exam_questions)

    letters = ["A", "B", "C", "D", "E", "F"]
    total = len(exam_questions)
    user_records = [] # list of dicts: {q, user_ans, is_correct}
    start_time = time.time()
    
    for idx, q in enumerate(exam_questions):
        clear_screen()
        print_header(exam_title)
        
        # Header info
        is_multi = len(q['answer']) > 1
        type_badge = f"{Colors.YELLOW}[Chọn {len(q['answer'])} đáp án]{Colors.RESET}" if is_multi else f"{Colors.CYAN}[Chọn 1 đáp án]{Colors.RESET}"
        print(f"{Colors.GREEN}{Colors.BOLD}══════════════════════════════════════════════════════════════════════")
        print(f"  📌 CÂU {q['id']} (Theo Đề Cương)   |   Tiến độ: {idx + 1}/{total} câu   |   {type_badge}")
        print(f"══════════════════════════════════════════════════════════════════════{Colors.RESET}")
        print(f"{Colors.BOLD}{q['question']}{Colors.RESET}\n")
        
        # Image notice & option to view
        if "image" in q and q["image"]:
            img_rel = q["image"]
            img_full = os.path.join(get_base_dir(), img_rel)
            print(f"{Colors.YELLOW}📷 [CÂU HỎI CÓ HÌNH ẢNH/SƠ ĐỒ GỐC]: {img_rel}{Colors.RESET}")
            print(f"   (Gõ {Colors.BOLD}'v'{Colors.RESET} hoặc {Colors.BOLD}'view'{Colors.RESET} để mở xem ảnh trực tiếp trên màn hình)\n")
        
        # Display options
        for opt_idx, opt_text in enumerate(q['options']):
            let = letters[opt_idx]
            print(f"  {Colors.BOLD}{let}.{Colors.RESET} {opt_text}")
        print()
        
        early_exit = False
        while True:
            try:
                prompt_text = f"👉 Nhập đáp án của bạn (VD: {'A, D, F' if is_multi else 'B'}, hoặc 's' để bỏ qua, 'q' để nộp bài): "
                raw_ans = input(f"{Colors.BOLD}{prompt_text}{Colors.RESET}").strip()
            except (EOFError, KeyboardInterrupt):
                early_exit = True
                break
            
            if raw_ans.lower() in ('v', 'view') and "image" in q and q["image"]:
                img_full = os.path.join(get_base_dir(), q["image"])
                if os.path.exists(img_full):
                    print(f"{Colors.GREEN}Đang mở hình ảnh sơ đồ...{Colors.RESET}")
                    try:
                        os.startfile(img_full)
                    except Exception as e:
                        print(f"Đường dẫn file ảnh: {img_full}")
                continue
            
            if raw_ans.lower() == 'q':
                try:
                    confirm = input("Bạn có chắc chắn muốn nộp bài sớm? (y/n): ").strip().lower()
                except (EOFError, KeyboardInterrupt):
                    confirm = 'y'
                if confirm == 'y':
                    early_exit = True
                    break
                continue
            
            if raw_ans.lower() == 's':
                user_ans = []
                break
            
            user_ans = parse_user_answer(raw_ans, len(q['options']))
            if user_ans:
                break
            else:
                print(f"{Colors.RED}Đáp án không hợp lệ. Vui lòng nhập A, B, C, D...{Colors.RESET}")
        
        if early_exit:
            break
        
        # Check correctness
        correct_ans = sorted(q['answer'])
        is_correct = (user_ans == correct_ans)
        user_records.append({
            "q": q,
            "user_ans": user_ans,
            "is_correct": is_correct
        })
        
        # If practice mode, show correct answer in GREEN immediately!
        if mode == 'practice':
            correct_letters = ", ".join([f"{letters[i]}" for i in correct_ans])
            if is_correct:
                print(f"\n{Colors.GREEN}{Colors.BOLD}✓ CHÍNH XÁC! Bạn đã chọn đúng: {correct_letters}{Colors.RESET}")
            else:
                user_str = ", ".join([letters[i] for i in user_ans]) if user_ans else "Chưa chọn"
                print(f"\n{Colors.RED}✗ CHƯA ĐÚNG! Bạn chọn: {user_str}{Colors.RESET}")
                # ĐÁP ÁN ĐÚNG HIỂN THỊ MÀU XANH LÁ CÂY
                print(f"{Colors.GREEN}{Colors.BOLD}★ ĐÁP ÁN ĐÚNG LÀ: [{correct_letters}]{Colors.RESET}")
                for ca in correct_ans:
                    print(f"{Colors.GREEN}   ➔ {letters[ca]}. {q['options'][ca]}{Colors.RESET}")
            
            if q.get('explanation'):
                print(f"\n{Colors.CYAN}💡 Giải thích: {q['explanation']}{Colors.RESET}")
            
            input(f"\nNhấn {Colors.BOLD}Enter{Colors.RESET} để tiếp tục câu tiếp theo...")
    
    # Calculate score
    end_time = time.time()
    elapsed = int(end_time - start_time)
    elapsed_m, elapsed_s = divmod(elapsed, 60)
    
    total_answered = len(user_records)
    correct_count = sum(1 for r in user_records if r["is_correct"])
    wrong_count = total_answered - correct_count
    score_10 = round((correct_count / total) * 10, 2) if total > 0 else 0
    
    # Render final result
    clear_screen()
    print_header("KẾT QUẢ BÀI THI TRẮC NGHIỆM")
    
    if score_10 >= 8.5:
        rank = f"{Colors.GREEN}XUẤT SẮC (A+){Colors.RESET}"
    elif score_10 >= 7.0:
        rank = f"{Colors.GREEN}GIỎI / KHÁ (B/A){Colors.RESET}"
    elif score_10 >= 5.5:
        rank = f"{Colors.YELLOW}TRUNG BÌNH (C){Colors.RESET}"
    elif score_10 >= 4.0:
        rank = f"{Colors.YELLOW}ĐẠT (D){Colors.RESET}"
    else:
        rank = f"{Colors.RED}CHƯA ĐẠT (F){Colors.RESET}"
        
    print(f"  Đề thi:             {Colors.BOLD}{exam_title}{Colors.RESET}")
    print(f"  Thời gian hoàn thành: {elapsed_m} phút {elapsed_s} giây")
    print(f"  Số câu làm đúng:    {Colors.GREEN}{Colors.BOLD}{correct_count} / {total} câu{Colors.RESET}")
    print(f"  Số câu làm sai:     {Colors.RED}{wrong_count} câu{Colors.RESET}")
    print(f"  Điểm số (Thang 10): {Colors.GREEN}{Colors.BOLD}{score_10} / 10.0{Colors.RESET}")
    print(f"  Xếp loại kết quả:   {rank}")
    print(f"======================================================================\n")
    
    # Ask if user wants to review or return to home
    while True:
        print(f"Các tùy chọn sau khi thi:")
        print(f"  {Colors.BOLD}{Colors.GREEN}[1]{Colors.RESET} 🏠 QUAY VỀ TRANG CHỦ / MENU CHỌN ĐỀ")
        print(f"  {Colors.BOLD}{Colors.CYAN}[2]{Colors.RESET} 🎲 THI TIẾP ĐỀ NGẪU NHIÊN 60 CÂU MỚI (Đảo đáp án)")
        print(f"  {Colors.BOLD}[3]{Colors.RESET} Xem lại các câu làm SAI (kèm đáp án đúng màu xanh lá)")
        print(f"  {Colors.BOLD}[4]{Colors.RESET} Xem lại TẤT CẢ các câu hỏi của đề")
        print(f"  {Colors.BOLD}[0]{Colors.RESET} Thoát chương trình\n")
        
        c = input(f"{Colors.BOLD}Nhập lựa chọn của bạn [0-4]: {Colors.RESET}").strip()
        if c in ('1', 'home', 'h'):
            return None  # Return to main menu (Trang chủ)
        elif c == '2':
            shuffled = list(load_database())
            random.shuffle(shuffled)
            return shuffled[:60], "🎲 Đề thi NGẪU NHIÊN 60 câu mới", True
        elif c == '3':
            review_questions([r for r in user_records if not r["is_correct"]], "DANH SÁCH CÁC CÂU LÀM SAI")
        elif c == '4':
            review_questions(user_records, "DANH SÁCH TẤT CẢ CÁC CÂU HỎI VÀ ĐÁP ÁN")
        elif c == '0':
            print(f"\n{Colors.CYAN}Cảm ơn bạn đã sử dụng hệ thống. Chúc bạn thi tốt!{Colors.RESET}\n")
            sys.exit(0)

def review_questions(records, title):
    clear_screen()
    print_header(title)
    if not records:
        print(f"{Colors.GREEN}Tuyệt vời! Không có câu hỏi nào để hiển thị.{Colors.RESET}\n")
        input("Nhấn Enter để quay lại...")
        return
        
    letters = ["A", "B", "C", "D", "E", "F"]
    for i, r in enumerate(records):
        q = r["q"]
        user_ans = r["user_ans"]
        correct_ans = q["answer"]
        is_corr = r["is_correct"]
        
        status = f"{Colors.GREEN}[✓ ĐÚNG]{Colors.RESET}" if is_corr else f"{Colors.RED}[✗ SAI]{Colors.RESET}"
        print(f"{Colors.BOLD}👉 CÂU {q['id']} (Theo Đề cương) • Câu {i + 1}/{len(records)} của bài thi: {status}{Colors.RESET}")
        print(f"{q['question']}")
        
        if "image" in q and q["image"]:
            print(f"{Colors.YELLOW}📷 [Sơ đồ/Hình ảnh gốc]: {q['image']}{Colors.RESET}")
            
        print("\nCác phương án:")
        for opt_idx, opt_text in enumerate(q['options']):
            let = letters[opt_idx]
            if opt_idx in correct_ans:
                # ĐÁP ÁN ĐÚNG LUÔN HIỂN THỊ MÀU XANH LÁ CÂY
                print(f"  {Colors.GREEN}{Colors.BOLD}➔ {let}. {opt_text}  (Đáp án đúng ★){Colors.RESET}")
            elif opt_idx in user_ans:
                print(f"  {Colors.RED}✗ {let}. {opt_text}  (Bạn đã chọn sai){Colors.RESET}")
            else:
                print(f"    {let}. {opt_text}")
                
        if q.get('explanation'):
            print(f"\n{Colors.CYAN}💡 Giải thích: {q['explanation']}{Colors.RESET}")
        print("-" * 70 + "\n")
        
    input(f"Nhấn {Colors.BOLD}Enter{Colors.RESET} để quay lại menu kết quả...")

def main():
    questions = load_database()
    while True:
        exam_questions, exam_title, is_random = select_exam_set(questions)
        while exam_questions:
            mode, do_shuffle, do_shuffle_options = select_mode(is_random)
            result = run_test(exam_questions, exam_title, mode, do_shuffle, do_shuffle_options)
            if result:
                exam_questions, exam_title, is_random = result
            else:
                break

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Đã dừng bài thi. Hẹn gặp lại bạn!{Colors.RESET}\n")
        sys.exit(0)
