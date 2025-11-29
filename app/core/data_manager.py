import json
import os
import time

# Projedeki tüm dosya okuma ve yazma işlemlerini merkezi olarak yöneten statik sınıf.
class DataManager:
    
    # Verilerin tutulacağı ana klasör yolunu belirten sınıf sabiti.
    DATA_FOLDER = "data"

    # Verilen dosya adının tam yolunu (path) oluşturan yardımcı statik metot.
    @staticmethod
