"""
Kịch bản kiểm thử tự động (Unit Test) cho các hàm tính toán lương.
Chạy file bằng lệnh: python -m unittest test_roster.py
"""

import unittest
from main import calculate_actual_pay


class TestRosterPayroll(unittest.TestCase):

    def test_active_player_pay(self):
        """Test Case 1: Tuyển thủ trạng thái 'Active' nhận đúng 100% lương."""
        active_mock = {
            "player_id": "T_TEST",
            "name": "Test Active",
            "salary": 4000.0,
            "status": "Active"
        }
        result = calculate_actual_pay(active_mock)
        self.assertEqual(result, 4000.0)

    def test_benched_player_pay(self):
        """Test Case 2: Tuyển thủ trạng thái 'Benched' nhận đúng 50% lương chi trả."""
        benched_mock = {
            "player_id": "T_TEST",
            "name": "Test Benched",
            "salary": 4000.0,
            "status": "Benched"
        }
        result = calculate_actual_pay(benched_mock)
        self.assertEqual(result, 2000.0)

    def test_missing_salary_key(self):
        """Bẫy biên nâng cao: Khi bản ghi thiếu trường dữ liệu, hàm phải ném ra KeyError."""
        corrupted_mock = {
            "player_id": "T_TEST",
            "name": "Test Error",
            "status": "Active"
            # Thiếu trường salary
        }
        with self.assertRaises(KeyError):
            calculate_actual_pay(corrupted_mock)


if __name__ == "__main__":
    unittest.main()