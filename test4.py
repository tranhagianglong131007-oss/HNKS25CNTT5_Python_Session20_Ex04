import unittest
from bai4 import calculate_pay

class TestRosterApp(unittest.TestCase):

    def test_calculate_pay_active(self):
        player = {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"}
        self.assertEqual(calculate_pay(player), 5000.0)

    def test_calculate_pay_benched(self):
        player = {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
        self.assertEqual(calculate_pay(player), 3000.0)

if __name__ == "__main__":
    unittest.main()
