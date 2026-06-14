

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


def display_roster(roster_list: list):
    print("\n=== ĐỘI HÌNH THI ĐẤU HIỆN TẠI ===")

    if not roster_list:
        print("Danh sách tuyển thủ hiện tại đang trống!")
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

    print("-" * len(header))


display_roster(roster)
