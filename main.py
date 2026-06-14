# PHÂN TÍCH YÊU CẦU & BẪY DỮ LIỆU (CODE REVIEW)

# 1. Bẫy dữ liệu rỗng (KeyError): API có thể trả về dictionary bị thiếu key score_a hoặc score_b. Ta xử lý bằng cách dùng try-except KeyError bên trong hàm determine_winner để trả về 'Data Error' thay vì làm sập chương trình.
# 2. Bẫy lỗi nhập liệu (ValueError): Trọng tài rất hay gõ nhầm chữ (VD: 'hai'). Ta tách riêng một hàm input_score dùng vòng lặp while True kết hợp try-except ValueError để ép người dùng nhập lại cho đến khi đúng số nguyên >= 0.
# 3. Bẫy logic ẩn (Tỷ số 0-0): Trận đấu 0-0 chưa chắc đã đá xong. Trong hàm update_score, ta kiểm tra if score_a == 0 and score_b == 0 thì bắt trọng tài nhập (y/n) để xác nhận trạng thái Completed hay Pending.
# 4. Bẫy lỗi menu: Nếu người dùng nhập linh tinh ngoài 1-5, luồng if-elif-else trong hàm main sẽ chặn lại bằng nhánh else và ghi log WARNING.
# 5. Clean Code & Logging: Tên biến/hàm đổi hết sang snake_case chuẩn PEP 8. Thêm docstrings cho mọi hàm. Thư viện logging được cấu hình để tự động ghi mọi hoạt động ra file tournament_app.log theo định dạng chuẩn.

import logging

# Cấu hình file log theo đúng định dạng yêu cầu của hệ thống
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S,%f'[:-3]
)

# Khởi tạo dữ liệu mẫu ban đầu
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def determine_winner(match):
    """Xác định đội chiến thắng, bẫy lỗi thiếu key dữ liệu."""
    if match.get("status") == "Pending":
        return "Not Started"
        
    try:
        # Bẫy lỗi KeyError ở đây nếu từ điển match không có trường score
        score_a = match["score_a"]
        score_b = match["score_b"]
    except KeyError as e:
        logging.error(f"Missing key in match data: {e}")
        return "Data Error"
        
    if score_a > score_b:
        return match.get("team_a")
    elif score_b > score_a:
        return match.get("team_b")
    else:
        return "Draw"

def display_matches(match_list):
    """Chức năng 1: Hiển thị danh sách trận đấu và kết quả."""
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return
        
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10}| {'Đội A':<15}| {'Đội B':<15}| {'Tỷ số':<8}| {'Trạng thái'}")
    
    # In dữ liệu danh sách
    for m in match_list:
        score_str = f"{m.get('score_a', 0)}-{m.get('score_b', 0)}"
        print(f"{m['match_id']:<10}| {m['team_a']:<15}| {m['team_b']:<15}| {score_str:<8}| {m['status']}")

def add_match(match_list):
    """Chức năng 2: Thêm một trận đấu mới vào hệ thống."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    
    # Bẫy lỗi để trống mã trận
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return
        
    # Bẫy lỗi trùng mã trận
    if any(m['match_id'] == match_id for m in match_list):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(f"Match ID {match_id} already exists.")
        return
        
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    
    # Bẫy lỗi để trống tên đội
    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return
        
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def input_score(team_name):
    """Hàm phụ trợ cho chức năng 3: Chuyên xử lý nhập liệu và bẫy lỗi ValueError."""
    while True:
        score_input = input(f"Nhập điểm {team_name}: ")
        try:
            score = int(score_input)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{score_input}'")

def update_score(match_list):
    """Chức năng 3: Cập nhật tỷ số trận đấu và xử lý trạng thái hoàn thành."""
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = next((m for m in match_list if m['match_id'] == match_id), None)
    
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
        
    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    score_a = input_score("Đội A")
    score_b = input_score("Đội B")
    
    target_match['score_a'] = score_a
    target_match['score_b'] = score_b
    
    # Xử lý logic ẩn: Tỷ số 0-0 cần xác nhận tay từ trọng tài
    if score_a == 0 and score_b == 0:
        confirm = input("\nTỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ")
        target_match['status'] = "Completed" if confirm.lower() == 'y' else "Pending"
    else:
        target_match['status'] = "Completed"
        
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def generate_report(match_list):
    """Chức năng 4: Báo cáo thống kê những trận đã hoàn thành."""
    logging.info("User generated tournament report.")
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    
    completed_matches = [m for m in match_list if m['status'] == 'Completed']
    
    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0")
        return
        
    count = 0
    for m in completed_matches:
        winner = determine_winner(m)
        print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
        count += 1
        
    print(f"\nTổng số trận đã hoàn thành: {count}")

def main():
    """Vòng lặp chính của hệ thống."""
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_matches(matches)
        elif choice == '2':
            add_match(matches)
        elif choice == '3':
            update_score(matches)
        elif choice == '4':
            generate_report(matches)
        elif choice == '5':
            logging.info("System closed and exited.")
            print("Đang thoát chương trình. Tạm biệt!")
            break
        else:
            # Bẫy lỗi menu nhập sai lựa chọn
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()

