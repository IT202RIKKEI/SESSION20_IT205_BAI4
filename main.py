
import logging

# mock data
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"  # Tuyển thủ dự bị
    }
]

# hàm cấu hình log
logging.basicConfig(
    filename="roster_management.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding="utf-8"
)


# ==================================
#   HÀM CHỨC NĂNG PHỤ TRỢ
# ==================================

# trùng id cầu thủ
def is_duplicate_id(roster_list: list, player_id: str) -> bool:

    for player in roster_list:
        if player_id == player['player_id']:
            return True
    return False


def calculate_actual_pay(player_dict: dict) -> float:
    p_id = player_dict.get("player_id", "Unknown")
    status = str(player_dict.get("status", "")).strip().title()
    base_salary = float(player_dict.get("salary", 0.0))

    if status == "Active":
        actual_salary = base_salary
    elif status == "Benched":
        actual_salary = base_salary * 0.5
    else:
        actual_salary = 0.0

    logging.info(
        f"Calculated pay for player {p_id} ({status}): {actual_salary}")
    return actual_salary


# tìm cầu thủ bằng id
def find_player_by_id(roster_list: list, player_id: str) -> int:

    for index, player in enumerate(roster_list):
        if player_id == player['player_id']:
            return index
    return -1
# hàm nhập id cầu thủ


def input_player_id() -> str:
    while True:
        player_id = input("Nhập vào id cầu thủ: ").strip().upper()

        if not player_id:
            print("id cầu thủ không được để trống!")
            continue

        # id cầu thủ trùng
        if is_duplicate_id(roster, player_id):
            print("id đã tồn tại!")
            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}")
            continue

        return player_id

# ==================================
#   HÀM CHỨC NĂNG CHÍNH
# ==================================

# chức năng 1 hiển thị danh sáccah đội hình


def display_roster(roster_list: list):
    print("\n=== ĐỘI HÌNH THI ĐẤU HIỆN TẠI ===")

    if not roster_list:
        print("Danh sách tuyển thủ hiện tại đang trống!")
        logging.info(
            "Người dùng xem danh sách chưa có cầu thủ nào! (empty)")
        return

    #
    header = f"| {'Mã số':<8} | {'Tên tuyển thủ':<18} | {'Vị trí':<12} | {'Mức lương ($)':<14} | {'Trạng thái':<10} |"
    print("-" * len(header))
    print(header)
    print("-" * len(header))

    for player in roster_list:
        player_name = f"{player['name']} [DỰ BỊ]" if player['status'] == "Benched" else player['name']
        row = f"| {player['player_id']:<8} | {player_name:<18} | {player['role']:<12} | {int(player['salary']):<14,} | {player['status']:<10} |"
        print(row)
    logging.info("Coach viewed the team roster.")

    print("-" * len(header))


# CHỨC NĂNG 2 Chiêu mộ tuyển thủ mới
# chiêu mộ cầu thủ
def sign_player(roster_list: list):

    # 1. nhập id
    player_id = input_player_id()

    # 2. nhập tên cầu thủ:
    while True:
        name = input("Nhập tên tuyển thủ: ").strip().title()

        if not name:
            print("tên không được để trống!")
            continue
        break
    # 3. Nhập vị trí thi đấu
    while True:
        role = input("Nhập vào vị trí thi đấu: ").strip().title()

        if not role:
            print("vị trí không được để trống!")
            continue
        break
    # 4. nhập vào mức lương
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))

            if salary < 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                logging.warning('Failed to sign player - Invalid salary input')
                continue
        except ValueError:
            print("Lương phải là số dương. Vui lòng nhập lại.")
            logging.warning('Failed to sign player - Invalid salary input')
        break

    # ok r thì thêm
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }

    roster_list.append(new_player)
    logging.info(f'Signed new player {name} with salary {salary}')


# *** Chức năng 3: Cập nhật lương & Trạng thái thi đấu
def update_player_status(roster_list: list):
    if not roster_list:
        print("đội hình rỗng! không thể tính toán")
        return

    while True:
        player_id = input("Nhập vào id cầu thủ cần cập nhật: ").strip().upper()
        if not player_id:
            print("id cầu thủ không được để trống!")
            continue
        break

    index = find_player_by_id(roster_list, player_id)
    if index == -1:
        print(f"[Lỗi]: Không tìm thấy tuyển thủ nào có mã {player_id}!")
        logging.info(
            f"Failed to update player - Player ID {player_id} not found")
        return

    while True:
        try:
            sub_choice = int(input("""\nBạn muốn cập nhật:
1. Cập nhật lương
2. Cập nhật trạng thái thi đấu
Chọn chức năng cập nhật (1-2): """))
            if sub_choice not in [1, 2]:
                print("[Lỗi]: Lựa chọn không hợp lệ, vui lòng nhập số 1 hoặc 2!")
                continue
            break
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số nguyên 1 hoặc 2!")

    match sub_choice:
        case 1:
            old_salary = roster_list[index]['salary']
            while True:
                try:
                    salary = float(input("Nhập mức lương hàng tháng mới: "))
                    if salary < 0:
                        print("Lương phải là số dương. Vui lòng nhập lại.")
                        logging.warning(
                            'Failed to update player - Invalid salary input')
                        continue
                    break
                except ValueError:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    logging.warning(
                        'Failed to update player - Invalid salary input')

            roster_list[index]['salary'] = salary
            print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
            logging.info(
                f"Updated player {player_id} salary from {old_salary} to {salary}")

        case 2:
            old_status = roster_list[index]['status']
            if old_status == "Active":
                roster_list[index]['status'] = "Benched"
            else:
                roster_list[index]['status'] = "Active"

            new_status = roster_list[index]['status']
            print(
                f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id} từ {old_status} sang {new_status}.")
            logging.info(
                f"Updated player {player_id} status from {old_status} to {new_status}")


# chức năng 4 Báo cáo quỹ lương hàng tháng


def generate_payroll_report(roster_list: list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("đội hình rỗng! không thể tính toán")
        return

    header = f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}"
    print(header)
    print("-" * 75)

    total_payroll = 0.0
    lines_to_print = []

    try:
        for player in roster_list:
            p_id = player["player_id"]
            name = player["name"]
            status = player["status"]
            base_salary = float(player["salary"])

            # check
            if status.strip().title() == "Active":
                actual_salary = base_salary
            elif status.strip().title() == "Benched":
                actual_salary = base_salary * 0.5

            total_payroll += actual_salary
            row = f"{p_id:<8} | {name:<15} | {status:<10} | {base_salary:<12,.1f} | {actual_salary:,.1f}"
            lines_to_print.append(row)

        for line in lines_to_print:
            print(line)

        print("-" * 75)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,}")
        logging.info(
            f"Generated monthly payroll report. Total: {total_payroll}")

    except Exception as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 75)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {e}")

# ==================================
#   HÀM THỰC THI CHÍNH
# ==================================


def main():
    while True:
        try:
            print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
            print("1. Xem đội hình thi đấu hiện tại")
            print("2. Chiêu mộ tuyển thủ mới")
            print("3. Cập nhật lương & Trạng thái thi đấu")
            print("4. Báo cáo quỹ lương hàng tháng")
            print("5. Thoát hệ thống")
            print("==================================================")

            choice = int(input("Chọn chức năng (1-5): "))

            match choice:
                case 1:
                    display_roster(roster)
                case 2:
                    sign_player(roster)
                case 3:
                    update_player_status(roster)
                case 4:
                    generate_payroll_report(roster)
                case 5:
                    print(
                        "\nĐã đóng hệ thống quản lý đội hình. Phiên làm việc kết thúc!")
                    break
                case _:
                    print(
                        "[Lỗi]: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5!")

        except ValueError:
            print("[Lỗi]: Vui lòng chỉ nhập số nguyên từ 1 đến 5!")


if __name__ == "__main__":
    main()
