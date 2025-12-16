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
            return []

        # Dosyanın fiziksel olarak var olup olmadığını kontrol et
        if not os.path.exists(file_path):
            # Dosya yoksa, ilk oluşum için boş bir liste kaydetmeyi deneyebiliriz veya direkt boş döneriz.
            print(f"[BİLGİ] '{filename}' dosyası bulunamadı. Yeni bir veritabanı gibi davranılacak.")
            return []

        try:
            # Dosyayı okuma modunda ve UTF-8 kodlamasıyla aç
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                
                # Okunan verinin liste formatında olup olmadığını teyit et
                if isinstance(data, list):
                    return data
                else:
                    print(f"[UYARI] '{filename}' dosyasındaki veri formatı hatalı (Liste bekleniyordu).")
                    return []
                    
        except json.JSONDecodeError:
            # JSON formatı bozuksa
            print(f"[HATA] '{filename}' dosyası okunamadı. JSON formatı bozuk olabilir.")
            return []
        except Exception as e:
            # Bilinmeyen diğer hatalar için
            print(f"[KRİTİK HATA] Dosya okunurken beklenmedik bir hata oluştu: {e}")
            return []

    # Verilen veri listesini belirtilen JSON dosyasına kaydeden statik metot.
    @staticmethod
    def save_data(filename, data):
        # Dosya yolunu al
        file_path = DataManager._get_file_path(filename)

        # Verinin liste tipinde olduğundan emin ol (Veri bütünlüğü için)
        if not isinstance(data, list):
            print("[HATA] Kaydedilecek veri bir liste (List) formatında olmalıdır.")
            return False

        try:
            # Dosyayı yazma modunda aç
            with open(file_path, 'w', encoding='utf-8') as file:
                # JSON verisini dosyaya yaz (indent=4 okunabilirlik sağlar)
                json.dump(data, file, ensure_ascii=False, indent=4)
                
            # Başarılı kayıt durumunda true dönülebilir veya log basılabilir
            # print(f"[BAŞARILI] Veriler '{filename}' dosyasına kaydedildi.")
            return True
            
        except PermissionError:
            print(f"[HATA] '{filename}' dosyasına yazma izni yok.")
            return False
        except Exception as e:
            print(f"[KRİTİK HATA] Veri kaydedilirken hata oluştu: {e}")
            return False