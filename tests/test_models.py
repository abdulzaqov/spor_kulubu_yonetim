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
