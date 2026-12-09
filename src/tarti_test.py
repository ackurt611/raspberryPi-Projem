#!/usr/bin/env python3
"""Tartı testi: HX711 + load cell ağırlık değişimini gösterir.

Kullanım:
  1. Tartı boşken başlat; ilk birkaç saniyede sıfır noktası (dara) alınır.
  2. Üstüne bir şey koy, "fark" değerinin belirgin şekilde değiştiğini gör.
  3. 1 kg paket koyarsan, ekrandaki fark / 1000 = ölçek katsayısı (not al).
  Çıkmak için Ctrl+C.
"""
import statistics
import time

import lgpio

DT = 5    # HX711 DT  -> GPIO5 (pin 29)
SCK = 6   # HX711 SCK -> GPIO6 (pin 31)
TERS = True  # yük konunca değer eksi yönde geliyor, işareti çevir

h = lgpio.gpiochip_open(0)
lgpio.gpio_claim_input(h, DT)
lgpio.gpio_claim_output(h, SCK, 0)


def ham_oku(zaman_asimi=1.0):
    """HX711'den tek bir 24 bit okuma (kanal A, kazanç 128)."""
    baslangic = time.time()
    while lgpio.gpio_read(h, DT) == 1:  # veri hazır olunca DT 0 olur
        if time.time() - baslangic > zaman_asimi:
            return None
        time.sleep(0.001)
    deger = 0
    for _ in range(24):
        lgpio.gpio_write(h, SCK, 1)
        lgpio.gpio_write(h, SCK, 0)
        deger = (deger << 1) | lgpio.gpio_read(h, DT)
    # 25. darbe: sonraki okuma kanal A, kazanç 128
    lgpio.gpio_write(h, SCK, 1)
    lgpio.gpio_write(h, SCK, 0)
    if deger & 0x800000:  # ikiye tümleyen -> negatif sayı
        deger -= 1 << 24
    return -deger if TERS else deger


def ortalama_oku(adet=10):
    """Birkaç okumanın medyanı (ani sıçramaları eler)."""
    okumalar = [v for v in (ham_oku() for _ in range(adet)) if v is not None]
    return statistics.median(okumalar) if okumalar else None


try:
    print("Tartı boş olsun, dara alınıyor...")
    time.sleep(1)
    dara = ortalama_oku(20)
    if dara is None:
        raise SystemExit("HX711'den veri gelmiyor: DT/SCK/VCC/GND bağlantılarını kontrol et.")
    print(f"Dara (sıfır noktası): {dara:.0f}")
    print("Şimdi tartıya bir şey koy. Çıkmak için Ctrl+C.\n")
    while True:
        deger = ortalama_oku(5)
        if deger is None:
            print("okuma yok")
        else:
            print(f"ham: {deger:>10.0f}   fark: {deger - dara:>10.0f}")
        time.sleep(0.3)
except KeyboardInterrupt:
    print("\nBitti.")
finally:
    lgpio.gpiochip_close(h)
