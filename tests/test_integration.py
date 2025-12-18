import unittest
import sys
import os
import shutil
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.modules.member_module.member_manager import MemberManager
from app.modules.finance_module.finance_manager import FinanceManager

class TestIntegration(unittest.TestCase):
    """
    Modüllerin entegrasyon testlerini yapar.
    Gerçek dosya sistemi yerine test dosyaları kullanılır.
    """

    def setUp(self):
        """Her testten önce çalışır."""
        # Test dosyalarını ayarla
        self.test_member_file = "test_members_int.json"
        self.test_finance_file = "test_finance_int.json"
        
        MemberManager.DATA_FILE = self.test_member_file
        FinanceManager.DATA_FILE = self.test_finance_file
        
        self.mm = MemberManager()
        self.fm = FinanceManager()

    def tearDown(self):
        """Her testten sonra çalışır, temizlik yapar."""
        if os.path.exists("data/" + self.test_member_file):
            os.remove("data/" + self.test_member_file)
        if os.path.exists("data/" + self.test_finance_file):
            os.remove("data/" + self.test_finance_file)

    def test_full_scenario(self):
        """
        Senaryo:
        1. Üye ekle.
        2. Üyeden aidat al (Finans'a işle).
        3. Raporları kontrol et.
        """
        
        # 1. Üye Ekle
        self.mm.add_item(
            name="Test", surname="Scenario", phone="5550000000",
            email="test@sc.com", birth_year="2000", weight="70",
            height="175", membership_type="Gold"
        )
        self.assertEqual(len(self.mm.members), 1)
        
        # 2. Aidat Al
        self.fm.add_item(
            type="GELİR", category="Aidat", amount="1000", 
            description="Test Üyesi Aidatı"
        )
        self.assertEqual(len(self.fm.transactions), 1)
        
        # 3. Kontrol
        trans = self.fm.transactions[0]
        self.assertEqual(trans.amount, 1000.0)
        self.assertEqual(trans.t_type, "GELİR")

if __name__ == '__main__':
    unittest.main()