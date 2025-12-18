import unittest
import sys
import os

# Ana dizini path'e ekle
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.modules.member_module.member import Member
from app.modules.hr_module.staff import Staff
from app.modules.finance_module.transaction import Transaction
from app.modules.facility_module.facility_manager import FacilityManager

class TestValidations(unittest.TestCase):
    """
    Proje genelindeki statik validasyon metodlarını test eder.
    Bu testler, veri bütünlüğünü sağlamak için kritiktir.
    """

    def test_email_validation(self):
        """Member sınıfındaki email doğrulama testleri."""
        # Geçerli senaryolar
        self.assertTrue(Member.validate_email_format("test@example.com"))
        self.assertTrue(Member.validate_email_format("ali.veli@okul.edu.tr"))
        
        # Geçersiz senaryolar
        self.assertFalse(Member.validate_email_format("hataliemail"))
        self.assertFalse(Member.validate_email_format("test@com"))
        self.assertFalse(Member.validate_email_format(""))
        self.assertFalse(Member.validate_email_format(None))

    def test_phone_validation(self):
        """Staff sınıfındaki telefon doğrulama testleri."""
        # Geçerli
        self.assertTrue(Staff.validate_phone_number("5551234567"))
        
        # Geçersiz
        self.assertFalse(Staff.validate_phone_number("123")) # Çok kısa
        self.assertFalse(Staff.validate_phone_number("abcdefghij")) # Rakam değil

    def test_amount_validation(self):
        """Transaction sınıfındaki tutar doğrulama testleri."""
        self.assertTrue(Transaction.validate_amount(100))
        self.assertTrue(Transaction.validate_amount("50.50"))
        
        self.assertFalse(Transaction.validate_amount(0))
        self.assertFalse(Transaction.validate_amount(-50))
        self.assertFalse(Transaction.validate_amount("abc"))

    def test_date_validation(self):
        """FacilityManager sınıfındaki tarih doğrulama testleri."""
        self.assertTrue(FacilityManager.validate_date_string("2025-01-01"))
        
        self.assertFalse(FacilityManager.validate_date_string("01-01-2025"))
        self.assertFalse(FacilityManager.validate_date_string("2025/01/01"))
        self.assertFalse(FacilityManager.validate_date_string("Bugün"))

if __name__ == '__main__':
    unittest.main()