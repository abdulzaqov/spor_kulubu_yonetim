import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.modules.member_module.member import Member
from app.modules.hr_module.staff import Trainer, OfficeStaff

class TestModels(unittest.TestCase):
    """
    Veri modellerinin (Classes) doğru çalışıp çalışmadığını test eder.
    Encapsulation ve Property kurallarını denetler.
    """

    def test_member_creation(self):
        """Üye nesnesi oluşturma ve property testleri."""
        m = Member("1", "Ali", "Veli", "5551234567", "ali@mail.com", "1990", 80, 180, "Gold")
        
        # İsimlerin formatlanması kontrolü
        self.assertEqual(m.name, "Ali") # Capitalize
        self.assertEqual(m.surname, "VELI") # Upper

        # Hatalı atama testi (Setter validasyonu)
        with self.assertRaises(ValueError):
            m.weight = -5 # Negatif kilo hatası
            
        with self.assertRaises(ValueError):
            m.phone = "abc" # Hatalı telefon

    def test_trainer_salary(self):
        """Antrenör maaş hesaplama (Polymorphism) testi."""
        # 17002 Taban maaş, 10 ders
        t = Trainer("1", "Coach", "X", "5559998877", 17002, 10)
        
        # Beklenen: (17002 + (10 * 500)) * 0.80 (Vergi sonrası)
        # (17002 + 5000) * 0.80 = 22002 * 0.80 = 17601.6
        salary = t.calculate_total_salary()
        self.assertAlmostEqual(salary, 17601.6, places=1)

    def test_office_staff_salary(self):
        """Ofis personeli maaş hesaplama testi."""
        # 17002 Taban maaş, 10 saat mesai
        o = OfficeStaff("2", "Office", "Y", "5551112233", 17002, 10)
        
        # Beklenen: (17002 + (10 * 200 * 1.5)) * 0.85 (Vergi sonrası)
        # (17002 + 3000) * 0.85 = 20002 * 0.85 = 17001.7
        salary = o.calculate_total_salary()
        self.assertAlmostEqual(salary, 17001.7, places=1)

if __name__ == '__main__':
    unittest.main()