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
