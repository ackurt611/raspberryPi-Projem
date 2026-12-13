#!/usr/bin/env python3
"""Tartı kalibrasyonu: ağırlığı bilinen bir cisimle ölçek katsayısını bulur.

Kullanım (Thonny'de Run):
  1. Tartı boşken başlat, dara alınır.
  2. Hassas tartıda tarttığın cismi tartının ortasına koy.
  3. Shell'e gramını yaz (sadece rakam), Enter.
  4. Katsayı hesaplanır, ~/tarti_katsayi.txt dosyasına kaydedilir,
     ardından ekranda canlı gram gösterilir. Durdurmak için Stop.
"""
import os
import statistics
import time

import lgpio

DT = 5    # HX711 DT  -> GPIO5 (pin 29)
SCK = 6   # HX711 SCK -> GPIO6 (pin 31)
TERS = True  # yük konunca değer eksi yönde geliyor, işareti çevir
KAYIT = os.path.expanduser("~/tarti_katsayi.txt")

h = lgpio.gpiochip_open(0)
lgpio.gpio_claim_input(h, DT)
lgpio.gpio_claim_output(h, SCK, 0)


def ham_oku(zaman_asimi=1.0):
    baslangic = time.time()
    while lgpio.gpio_read(h, DT) == 1:
        if time.time() - baslangic > zaman_asimi:
            return None
        time.sleep(0.001)
    deger = 0
    for _ in range(24):
        lgpio.gpio_write(h, SCK, 1)
        lgpio.gpio_write(h, SCK, 0)
        deger = (deger << 1) | lgpio.gpio_read(h, DT)
    lgpio.gpio_write(h, SCK, 1)
    lgpio.gpio_write(h, SCK, 0)
    if deger & 0x800000:
        deger -= 1 << 24
    return -deger if TERS else deger


def ortalama_oku(adet=10):
    okumalar = [v for v in (ham_oku() for _ in range(adet)) if v is not None]
    return statistics.median(okumalar) if okumalar else None


try:
    print("Tarti bos olsun, dara aliniyor...")
    time.sleep(2)
    dara = ortalama_oku(30)
    if dara is None:
        raise SystemExit("HX711'den veri gelmiyor: baglantilari kontrol et.")
    print(f"Dara: {dara:.0f}\n")

    print("Agirligini bildigin cismi tartinin ortasina koy.")
    gram = float(input("Kac gram? (sadece rakam yaz, Enter): ").replace(",", "."))
    print("Olculuyor, dokunma...")
    time.sleep(3)
    fark = ortalama_oku(30) - dara
    print(f"\nFark: {fark:.0f}")
    if abs(fark) < 500:  # bosta gurultu ~±50; bundan kucuk fark = sinyal yok
        raise SystemExit("Fark cok kucuk: load cell'den sinyal gelmiyor. "
                         "Load cell kablolarini (ozellikle kirmizi E+) kontrol et. Katsayi KAYDEDILMEDI.")
    if fark < 0:
        raise SystemExit("Fark eksi cikti: koddaki TERS degerini degistir "
                         "(True ise False yap) ve tekrar calistir. Katsayi KAYDEDILMEDI.")
    katsayi = fark / gram
    print(f"KATSAYI: {katsayi:.2f}  (1 gram = {katsayi:.2f} birim)")
    with open(KAYIT, "w") as f:
        f.write(f"{katsayi}\n")
    print(f"Kaydedildi: {KAYIT}\n")

    print("Canli olcum (gram). Cismi kaldirip baska seyler koyarak dene. Durdurmak icin Stop.\n")
    while True:
        deger = ortalama_oku(5)
        if deger is not None:
            print(f"{(deger - dara) / katsayi:8.1f} g")
        time.sleep(0.3)
except KeyboardInterrupt:
    print("\nBitti.")
finally:
    lgpio.gpiochip_close(h)
