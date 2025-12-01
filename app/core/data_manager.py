import json
import os
import time

# Projedeki tüm dosya okuma ve yazma işlemlerini merkezi olarak yöneten statik sınıf.
class DataManager:
    
    # Verilerin tutulacağı ana klasör yolunu belirten sınıf sabiti.
    DATA_FOLDER = "data"

    # Verilen dosya adının tam yolunu (path) oluşturan yardımcı statik metot.
    @staticmethod
    def _get_file_path(filename):
        # Klasörün var olup olmadığını kontrol et
        if not os.path.exists(DataManager.DATA_FOLDER):
            try:
                # Eğer klasör yoksa oluştur
                os.makedirs(DataManager.DATA_FOLDER)
                print(f"[SİSTEM] '{DataManager.DATA_FOLDER}' klasörü oluşturuldu.")
            except OSError as e:
                print(f"[HATA] Klasör oluşturulurken hata: {e}")
                return None
        
