"""HX711 + load cell okuma modülü (lgpio ile bit-bang, sudo gerekmez).

DT = GPIO5, SCK = GPIO6. Kanal A, kazanç 128.
Load cell A+/A- ters bağlı olduğu için ham değerin işareti çevrilir.

Doğrudan çalıştırılırsa canlı okuma yapar:
    python3 tarti.py        -> kalibrasyon varsa gram, yoksa ham değer
"""
import json
import os
import time

import lgpio

DT = 5
SCK = 6
KALIBRASYON_DOSYASI = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "kalibrasyon.json"
)
DOYGUN = 0x7FFFFF  # 24 bit ADC'nin uç değeri; sürekli görülüyorsa sinyal yok demektir


class TartiHatasi(Exception):
    pass


class Tarti:
    def __init__(self, dt=DT, sck=SCK, chip=0):
        self.dt = dt
        self.sck = sck
        self.h = lgpio.gpiochip_open(chip)
        lgpio.gpio_claim_input(self.h, dt)
        lgpio.gpio_claim_output(self.h, sck, 0)
        self.ofset = 0.0
        self.olcek = 1.0
        self.kalibre = False
        self.kalibrasyonu_yukle()
        time.sleep(0.1)  # HX711 açılışta kendine gelsin

    # --- Ham okuma -------------------------------------------------------
    def _hazir(self):
        return lgpio.gpio_read(self.h, self.dt) == 0

    def ham_oku(self, zaman_asimi=1.0):
        """Tek bir 24 bitlik okuma (işareti düzeltilmiş)."""
        bitis = time.monotonic() + zaman_asimi
        while not self._hazir():
            if time.monotonic() > bitis:
                raise TartiHatasi(
                    "HX711 yanıt vermiyor (DT hiç LOW olmadı). "
                    "VCC/GND/DT/SCK kablolarını kontrol et."
                )
            time.sleep(0.001)
        deger = 0
        for _ in range(24):
            lgpio.gpio_write(self.h, self.sck, 1)
            lgpio.gpio_write(self.h, self.sck, 0)
            deger = (deger << 1) | lgpio.gpio_read(self.h, self.dt)
        # 25. darbe: sonraki okuma da kanal A, kazanç 128
        lgpio.gpio_write(self.h, self.sck, 1)
        lgpio.gpio_write(self.h, self.sck, 0)
        if deger & 0x800000:  # 24 bit ikiye tümleyen
            deger -= 1 << 24
        return -deger  # A+/A- ters bağlı -> işaret çevrilir

    def ortalama_ham(self, n=10):
        """n okuma alır, en uçtaki %20'leri atıp kalanların ortalamasını döner.

        Bit-bang okumada ara sıra bozuk değer gelebilir; uçları atmak bunları eler.
        """
        okumalar = sorted(self.ham_oku() for _ in range(n))
        k = n // 5
        orta = okumalar[k : n - k] or okumalar
        return sum(orta) / len(orta)

    # --- Gram ------------------------------------------------------------
    def gram(self, n=10):
        if not self.kalibre:
            raise TartiHatasi("Kalibrasyon yok. Önce: python3 kalibrasyon.py")
        return (self.ortalama_ham(n) - self.ofset) / self.olcek

    # --- Kalibrasyon dosyası --------------------------------------------
    def kalibrasyonu_yukle(self, dosya=KALIBRASYON_DOSYASI):
        try:
            with open(dosya, encoding="utf-8") as f:
                veri = json.load(f)
            self.ofset = float(veri["ofset"])
            self.olcek = float(veri["olcek"])
            self.kalibre = True
        except (OSError, KeyError, ValueError):
            self.kalibre = False
        return self.kalibre

    def kalibrasyonu_kaydet(self, ofset, olcek, dosya=KALIBRASYON_DOSYASI):
        self.ofset = float(ofset)
        self.olcek = float(olcek)
        self.kalibre = True
        with open(dosya, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "ofset": self.ofset,
                    "olcek": self.olcek,
                    "tarih": time.strftime("%Y-%m-%d %H:%M"),
                },
                f,
                indent=2,
            )

    # --- Kaynak yönetimi -------------------------------------------------
    def kapat(self):
        if self.h is not None:
            lgpio.gpiochip_close(self.h)
            self.h = None

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.kapat()


if __name__ == "__main__":
    with Tarti() as t:
        print("Kalibrasyon:", "var (gram)" if t.kalibre else "yok (ham değer)")
        print("Çıkmak için Ctrl+C")
        try:
            while True:
                if t.kalibre:
                    print(f"{t.gram(5):8.1f} g")
                else:
                    ham = t.ortalama_ham(5)
                    uyari = "  <-- DOYGUN, sinyal yok?" if abs(ham) >= DOYGUN - 1 else ""
                    print(f"{ham:10.0f}{uyari}")
                time.sleep(0.2)
        except KeyboardInterrupt:
            pass
