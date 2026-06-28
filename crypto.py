import os
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class KriptoMotoru:
    def __init__(self, sifre: str):
        # Girilen şifreyi 32 byte (256-bit) uzunluğuna sabitleyerek AES anahtarı yapıyoruz
        self.anahtar = sifre.encode().ljust(32, b'\0')[:32]
        self.backend = default_backend()

    def veri_sifrele(self, ham_veri: bytes) -> bytes:
        """Dosya içeriklerini şifreler."""
        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(self.anahtar), modes.CTR(iv), backend=self.backend)
        encryptor = cipher.encryptor()
        sifreli_veri = encryptor.update(ham_veri) + encryptor.finalize()
        return iv + sifreli_veri

    def veri_coz(self, sifreli_veri_bütün: bytes) -> bytes:
        """Dosya içeriklerinin şifresini çözer."""
        if len(sifreli_veri_bütün) < 16:
            return b""
        iv = sifreli_veri_bütün[:16]
        gercek_sifreli_veri = sifreli_veri_bütün[16:]
        cipher = Cipher(algorithms.AES(self.anahtar), modes.CTR(iv), backend=self.backend)
        decryptor = cipher.decryptor()
        return decryptor.update(gercek_sifreli_veri) + decryptor.finalize()

    def dosya_adi_sifrele(self, ham_isim: str) -> str:
        """Dosya ismini şifreler ve Windows uyumlu güvenli bir metne çevirir."""
        iv = b"\x00" * 16  # Dosya isimleri sabit kalmalı ki canlı izleyici dosyayı takip edebilsin
        cipher = Cipher(algorithms.AES(self.anahtar), modes.CTR(iv), backend=self.backend)
        encryptor = cipher.encryptor()
        sifreli_bytes = encryptor.update(ham_isim.encode('utf-8')) + encryptor.finalize()
        # Dosya adı olarak kullanılabilmesi için Base64 formatına çeviriyoruz
        gerekli_isim = base64.urlsafe_b64encode(sifreli_bytes).decode('utf-8')
        return gerekli_isim + ".enc"

    def dosya_adi_coz(self, sifreli_isim: str) -> str:
        """Şifreli dosya ismini orijinal haline döndürür."""
        if not sifreli_isim.endswith(".enc"):
            return sifreli_isim
        try:
            temiz_isim = sifreli_isim[:-4]
            sifreli_bytes = base64.urlsafe_b64decode(temiz_isim.encode('utf-8'))
            iv = b"\x00" * 16
            cipher = Cipher(algorithms.AES(self.anahtar), modes.CTR(iv), backend=self.backend)
            decryptor = cipher.decryptor()
            cozulmus_bytes = decryptor.update(sifreli_bytes) + decryptor.finalize()
            return cozulmus_bytes.decode('utf-8')
        except Exception:
            return "cozulemeyen_dosya.enc"