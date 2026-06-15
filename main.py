"""
Hệ thống quản lý đội hình và quỹ lương tuyển thủ Rikkei Esports.
Môi trường thực thi: Python 3.x Terminal.
"""

import logging
import datetime

# --- CẤU HÌNH LOGGING THEO CHUẨN ĐỀ BÀI ---
class CustomFormatter(logging.Formatter):
    """Bộ tùy biến định dạng để hiển thị mili-giây dạng dấy phẩy [YYYY-MM-DD HH:MM:SS,mmm]"""
    def formatTime(self, record, datefmt=None):
        ct = datetime.datetime.fromtimestamp(record.created)
        t = ct.strftime('%Y-%m-%d %H:%M:%S')
        s = f"{t},{int(record.msecs):03d}"
        return s

LOG_FILE = "roster_app.log"
logger = logging.getLogger("RikkeiEsports")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(LOG_FILE, mode='a', encoding='utf-8')
formatter = CustomFormatter('[%(asctime)s] - [%(levelname)s] - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# --- DATABASE KHỞI TẠO MẪU (MOCK DATA) ---
roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]


# --- TẦNG HÀM PHỤ TRỢ (HELPER FUNCTIONS) ---
def calculate_actual_pay(player_dict: dict) -> float:
    """
    Tính toán số lương thực nhận của một tuyển thủ dựa trên trạng thái thi đấu.
    Active: 100% lương | Benched: 50% lương.
    Thọc thẳng bẫy KeyError nếu thiếu key 'salary' hoặc 'status'.
    """
    if "salary" not in player_dict:
        raise KeyError("salary")
    if "status" not in player_dict:
        raise KeyError("status")

    base_salary = float(player_dict["salary"])
    status = str(player_dict["status"]).strip().title()

    if status == "Active":
        return base_salary
    elif status == "Benched":
        return base_salary * 0.5
    return 0.0


# --- TẦNG HÀM NGHIỆP VỤ CHÍNH (CORE BUSINESS) ---
def display_roster(roster_list: list) -> None:
    """Chức năng 1: Hiển thị danh sách đội hình thi đấu dạng bảng, bẫy lỗi KeyError dữ liệu rỗng."""
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        logger.info("Coach viewed the team roster.")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 75)

    for player in roster_list:
        try:
            p_id = player.get("player_id", "Unknown")
            name = player.get("name", "Unknown")
            role = player.get("role", "Unknown")
            salary = player.get("salary", 0.0)
            status = player.get("status", "Unknown")  # Bẫy 1 - Tránh sập nếu khuyết thiếu status

            # Nếu trạng thái là dự bị, thêm thẻ ghi chú nổi bật bên cạnh tên
            display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
            print(f"{p_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f:<12} | {status}")
        except Exception as e:
            print(f"Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logger.error(f"Unexpected error while displaying player record: {e}")

    logger.info("Coach viewed the team roster.")


def sign_player(roster_list: list) -> None:
    """Chức năng 2: Chiêu mộ tuyển thủ mới, bẫy lỗi nhập số và chống trùng lặp mã ID."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()  # Bẫy 3 — Chuẩn hóa mã rác

    # Kiểm tra tính duy nhất của ID
    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logger.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()

    # Vòng lặp bẫy lỗi dữ liệu lương (Phải là số và phải dương)
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logger.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logger.info(f"Signed new player {name} with salary {salary}")


def update_player_status(roster_list: list) -> None:
    """Chức năng 3: Cập nhật mức lương hoặc hoán đổi trạng thái thi đấu của tuyển thủ."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break

    if not target_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logger.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {target_player['status']}")

    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    
    while True:
        choice = input("Chọn chức năng cập nhật (1-2): ").strip()
        if choice in ["1", "2"]:
            break
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2.")

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: ").strip())
                if new_salary <= 0:
                    print("Lương phải là số dương lớn hơn 0. Vui lòng nhập lại.")
                    continue
                break
            except ValueError:
                print("Mức lương phải là một con số hợp lệ. Vui lòng nhập lại.")

        old_salary = target_player["salary"]
        target_player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
        logger.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")

    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        while True:
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            if status_choice in ["1", "2"]:
                break
            print("Vui lòng chọn chính xác số 1 hoặc 2.")

        new_status = "Active" if status_choice == "1" else "Benched"
        target_player["status"] = new_status
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logger.info(f"Updated player {player_id} status to {new_status}")


def generate_payroll_report(roster_list: list) -> None:
    """Chức năng 4: Kết xuất báo cáo chi trả quỹ lương, bẫy lỗi mất mát key dữ liệu hoàn hảo."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 75)

    total_payroll = 0.0
    try:
        for player in roster_list:
            p_id = player["player_id"]
            name = player["name"]
            status = player["status"]
            base_salary = player["salary"]  # Nếu mất trường, dòng này tự kích hoạt KeyError

            # Bẫy lỗi 2 — Sử dụng hàm độc lập kiểm thử dòng tiền chuẩn xác
            actual_salary = calculate_actual_pay(player)
            total_payroll += actual_salary

            print(f"{p_id:<8} | {name:<15} | {status:<10} | {base_salary:,.1f:<12} | {actual_salary:,.1f}")

        print("-" * 75)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logger.info(f"Generated monthly payroll report. Total: {total_payroll}")

    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 75)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logger.error(f"Missing key while generating payroll report: {e}")


# --- ĐIỀU HƯỚNG MENU CHÍNH ---
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logger.info("Ticket management system closed.")  # Để đồng nhất log hệ thống tắt
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số tự 1 đến 5!")


if __name__ == "__main__":
    main()