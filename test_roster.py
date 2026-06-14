# Import hàm cần kiểm tra từ file main.py sang
from main import calculate_actual_pay


def test_calculate_pay_active():
    print("Đang chạy Test Case 1 (Tuyển thủ Active)...")
    player_active = {
        "player_id": "P01",
        "name": "Faker",
        "salary": 5000.0,
        "status": "Active"
    }
    result = calculate_actual_pay(player_active)
    # Khẳng định kết quả trả về bắt buộc phải bằng 5000.0
    assert result == 5000.0
    print("➔ Test Case 1: THÀNH CÔNG (Trả về đúng 100% lương: 5000.0)")


def test_calculate_pay_benched():
    print("Đang chạy Test Case 2 (Tuyển thủ Benched)...")
    player_benched = {
        "player_id": "P03",
        "name": "Ruler",
        "salary": 6000.0,
        "status": "Benched"
    }
    result = calculate_actual_pay(player_benched)
    # Khẳng định kết quả trả về bắt buộc phải bằng 3000.0
    assert result == 3000.0
    print("➔ Test Case 2: THÀNH CÔNG (Trả về đúng 50% lương: 3000.0)")


def run_all_tests():
    print("=== HỆ THỐNG TỰ ĐỘNG KIỂM THỬ ĐỘI HÌNH ===")
    try:
        test_calculate_pay_active()
        print("-" * 60)
        test_calculate_pay_benched()
        print("=" * 60)
        print("KẾT QUẢ: Toàn bộ Test Cases đều VƯỢT QUA (PASSED)!")
    except AssertionError:
        print("\n[THẤT BẠI]: Kết quả tính lương của hàm đang bị sai logic!")


if __name__ == "__main__":
    run_all_tests()
