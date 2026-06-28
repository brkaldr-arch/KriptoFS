import os
import sys
import time
import shutil
from crypto import KriptoMotoru

os.system("")

# Renk Kodları
YESIL = "\033[92m"
MAVI = "\033[94m"
UYARI = "\033[93m"
HATA = "\033[91m"
SIFIRLA = "\033[0m"
KALIN = "\033[1m"

KASA_YOLU = "C:\\Kasa"
GUVENLI_YOL = "C:\\Guvenli_Alan"
DOGRULAMA_DOSYASI = "gizli_dogrulama.sys"

def logo_yazdir():
    os.system("cls" if os.name == "nt" else "clear")
    print(YESIL + KALIN + """
██╗  ██╗██████╗ ██╗██████╗ ████████╗ ██████╗ ███████╗███████╗
██║ ██╔╝██╔══██╗██║██╔══██╗╚══██╔══╝██╔═══██╗██╔════╝██╔════╝
█████╔╝ ██████╔╝██║██████╔╝   ██║   ██║   ██║█████╗  ███████╗
██╔═██╗ ██╔══██╗██║██╔═══╝    ██║   ██║   ██║██╔══╝  ╚════██║
██║  ██╗██║  ██║██║██║        ██║   ╚██████╔╝██║     ███████║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═╝        ╚═╝    ╚═════╝ ╚═╝     ╚══════╝
      [V3.0 - TAM GİZLİLİK VE ŞİFRE DOĞRULAMA MOTORU]
""" + SIFIRLA)

def guvenli_alani_temizle():
    if os.path.exists(GUVENLI_YOL):
        try:
            shutil.rmtree(GUVENLI_YOL)
        except Exception:
            pass

def sifre_dogrula(motor) -> bool:
    """Şifrenin doğru olup olmadığını kontrol eder (Özellik 1)."""
    kontrol_dosyasi = os.path.join(KASA_YOLU, DOGRULAMA_DOSYASI)
    test_metni = b"GECERLI_ANAHTAR_SISTEMI_OK"
    
    # Eğer kasa ilk defa oluşturuluyorsa, doğrulama dosyasını yarat
    if not os.listdir(KASA_YOLU) or not os.path.exists(kontrol_dosyasi):
        sifreli_test = motor.veri_sifrele(test_metni)
        with open(kontrol_dosyasi, "wb") as f:
            f.write(sifreli_test)
        return True
    
    # Eğer zaten bir kasa varsa, şifreyi çözmeyi dene
    with open(kontrol_dosyasi, "rb") as f:
        sifreli_icerik = f.read()
    
    try:
        cozulmus_metin = motor.veri_coz(sifreli_icerik)
        return cozulmus_metin == test_metni
    except Exception:
        return False

def kasa_yukle(motor):
    print(MAVI + "[*] Kasa taranıyor ve gizli dosyalar çözülüyor..." + SIFIRLA)
    for dosya_adi in os.listdir(KASA_YOLU):
        if dosya_adi == DOGRULAMA_DOSYASI:
            continue
            
        kasa_dosya = os.path.join(KASA_YOLU, dosya_adi)
        if os.path.isfile(kasa_dosya):
            # Dosya adının şifresini çözüyoruz (Özellik 2)
            orjinal_ad = motor.dosya_adi_coz(dosya_adi)
            
            with open(kasa_dosya, "rb") as f:
                sifreli_icerik = f.read()
            try:
                cozulmus_icerik = motor.veri_coz(sifreli_icerik)
                guvenli_dosya = os.path.join(GUVENLI_YOL, orjinal_ad)
                with open(guvenli_dosya, "wb") as f:
                    f.write(cozulmus_icerik)
                print(YESIL + f"  [✓] Görünür Yapıldı: {orjinal_ad}" + SIFIRLA)
            except Exception:
                pass

def canli_izle_ve_senkronize_et(motor):
    old_files = {}
    if os.path.exists(GUVENLI_YOL):
        old_files = {d: os.path.getmtime(os.path.join(GUVENLI_YOL, d)) for d in os.listdir(GUVENLI_YOL) if os.path.isfile(os.path.join(GUVENLI_YOL, d))}

    print("\n" + YESIL + "="*60 + SIFIRLA)
    print(YESIL + KALIN + "  SİSTEM AKTİF: 'C:\\Guvenli_Alan' Klasörü Canlı İzleniyor..." + SIFIRLA)
    print(UYARI + "  Çıkış yapmak ve kasayı kilitlemek için CMD ekranında CTRL + C basın." + SIFIRLA)
    print(YESIL + "="*60 + SIFIRLA + "\n")

    while True:
        try:
            time.sleep(1)
            if not os.path.exists(GUVENLI_YOL):
                os.makedirs(GUVENLI_YOL)

            current_files = {d: os.path.getmtime(os.path.join(GUVENLI_YOL, d)) for d in os.listdir(GUVENLI_YOL) if os.path.isfile(os.path.join(GUVENLI_YOL, d))}

            # Yeni eklenen/düzenlenen dosyaları şifrele
            for dosya, mod_time in current_files.items():
                if dosya not in old_files or mod_time > old_files[dosya]:
                    guvenli_dosya = os.path.join(GUVENLI_YOL, dosya)
                    try:
                        time.sleep(0.2)
                        with open(guvenli_dosya, "rb") as f:
                            ham_icerik = f.read()
                        sifreli_icerik = motor.veri_sifrele(ham_icerik)
                        
                        # DOSYA ADINI DA ŞİFRELİYORUZ (Özellik 2)
                        sifreli_dosya_adi = motor.dosya_adi_sifrele(dosya)
                        kasa_dosya = os.path.join(KASA_YOLU, sifreli_dosya_adi)
                        
                        with open(kasa_dosya, "wb") as f:
                            f.write(sifreli_icerik)
                        print(MAVI + f"[GİZLENDİ & ŞİFRELENDİ] -> {dosya} (Disk Adı: {sifreli_dosya_adi})" + SIFIRLA)
                    except Exception:
                        pass

            # Silinen dosyaları kasadan kaldır
            for dosya in old_files:
                if dosya not in current_files:
                    sifreli_dosya_adi = motor.dosya_adi_sifrele(dosya)
                    kasa_dosya = os.path.join(KASA_YOLU, sifreli_dosya_adi)
                    if os.path.exists(kasa_dosya):
                        os.remove(kasa_dosya)
                        print(HATA + f"[KASADAN SİLİNDİ] -> {dosya}" + SIFIRLA)

            old_files = current_files

        except KeyboardInterrupt:
            print("\n" + HATA + "[!] Kapatma sinyali alındı. Güvenli alan imha ediliyor..." + SIFIRLA)
            guvenli_alani_temizle()
            print(YESIL + "[✓] Tüm izler temizlendi. Sistem güvenli." + SIFIRLA)
            break

def sistemi_baslat():
    logo_yazdir()
    guvenli_alani_temizle()
    
    if not os.path.exists(KASA_YOLU):
        os.makedirs(KASA_YOLU)
    os.makedirs(GUVENLI_YOL)
    
    sifre = input(UYARI + "[?] Giriş Şifrenizi Giriniz: " + SIFIRLA)
    if not sifre:
        print(HATA + "[!] Şifre boş bırakılamaz." + SIFIRLA)
        return
        
    motor = KriptoMotoru(sifre)
    
    # ŞİFRE DOĞRULAMA KONTROLÜ (Özellik 1)
    if not sifre_dogrula(motor):
        print("\n" + HATA + "[ERİŞİM REDDEDİLDİ] Yanlış Şifre Girdiniz! Sistem Kapatılıyor." + SIFIRLA)
        guvenli_alani_temizle()
        return

    print(YESIL + "[✓] Şifre Doğrulandı. Giriş Başarılı." + SIFIRLA)
    kasa_yukle(motor)
    canli_izle_ve_senkronize_et(motor)

if __name__ == "__main__":
    sistemi_baslat()