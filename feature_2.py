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


# trùng id cầu thủ
def is_duplicate_id(roster_list: list, player_id: str) -> bool:

    for player in roster_list:
        if player_id == player['player_id']:
            return True
    return False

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
            continue

        return player_id

# hàm nhập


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
                continue
        except ValueError:
            print("Lương phải là số dương. Vui lòng nhập lại.")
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
