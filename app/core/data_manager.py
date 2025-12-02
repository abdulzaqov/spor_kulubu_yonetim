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
        
        # Tam dosya yolunu birleştir ve döndür
        return os.path.join(DataManager.DATA_FOLDER, filename)

    # Belirtilen JSON dosyasından verileri güvenli bir şekilde okuyan statik metot.
    @staticmethod
    def load_data(filename):
        # Dosya yolunu al
        file_path = DataManager._get_file_path(filename)
        
        # Dosya yolu oluşturulamadıysa boş liste dön
        if file_path is None:
