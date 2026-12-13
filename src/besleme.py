#!/usr/bin/env python3
"""Otomatik kedi mama kabi - ana besleme programi (tek dosya, Thonny'de Run).

Iki modda calisir:
  "tarti": kaba istenen gram kadar mama EKLENENE kadar kapak acik kalir
           (HX711 + load cell, katsayi ~/tarti_katsayi.txt).
  "sure" : tarti yoksa/bozuksa kapak, gram / SANIYEDE_GRAM saniye acik kalir.
  "akis_testi": kapagi AKIS_TEST_SN saniye acar; dokulen mamayi mutfak
           tartisinda tart, gram / AKIS_TEST_SN = SANIYEDE_GRAM.
MOD = "oto" ise tarti calisiyorsa "tarti", calismiyorsa "sure" secilir.
"""
import os
import statistics
import time

import lgpio
from gpiozero import AngularServo

# ---------------- AYARLAR ----------------
MOD = "oto"            # "oto", "tarti", "sure" veya "akis_testi"
VARSAYILAN_GRAM = 40   # Enter'a basilirsa dokulecek miktar

SANIYEDE_GRAM = 15.0   # sure modu icin: akis_testi ile olcup buraya yaz
AKIS_TEST_SN = 2.0

PAY = 3                # tarti modu: hedefe bu kadar gram kala kapat (havadaki mama)
MAX_SURE = 20          # kapak en fazla kac saniye acik kalsin (guvenlik)
AKIS_SURESI = 5        # tarti modu: bu kadar sn artis yoksa hazne bos say
AKIS_ESIGI = 2         # artis sayilacak en az gram

SERVO_PIN = 18
KAPALI = 90
ACIK = 0

DT = 5                 # HX711 DT  -> GPIO5 (pin 29)
SCK = 6                # HX711 SCK -> GPIO6 (pin 31)
TERS = True            # yuk konunca ham deger eksi yonde geliyor
KATSAYI_DOSYASI = os.path.expanduser("~/tarti_katsayi.txt")
# -----------------------------------------

servo = AngularServo(SERVO_PIN, min_angle=0, max_angle=180,
                     min_pulse_width=0.0005, max_pulse_width=0.0025,
                     initial_angle=None)


def servo_git(aci, bekle=0.6):
    servo.angle = aci
    time.sleep(bekle)
    servo.detach()  # titremeyi onler


def kapat():
    servo_git(KAPALI)


def ac():
    servo_git(ACIK)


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


def katsayi_oku():
    try:
        with open(KATSAYI_DOSYASI) as f:
            k = float(f.read().strip())
        return k if k >= 1 else None  # -0.01 gibi bozuk katsayilari reddet
    except (OSError, ValueError):
        return None


def tarti_hazir_mi():
    katsayi = katsayi_oku()
    if katsayi is None:
        print("Gecerli tarti katsayisi yok (~/tarti_katsayi.txt).")
        return None
    if ortalama_oku(5) is None:
        print("HX711'den veri gelmiyor.")
        return None
    return katsayi


def besle_sure(gram):
    sure = min(gram / SANIYEDE_GRAM, MAX_SURE)
    print(f"[sure modu] Kapak {sure:.1f} sn acik kalacak (~{gram:.0f} g).")
    ac()
    try:
        time.sleep(sure)
    finally:
        kapat()
    print("Bitti.")


def besle_tarti(gram, katsayi):
    print("[tarti modu] Kaba dokunma, dara aliniyor...")
    dara = ortalama_oku(15)
    if dara is None:
        print("Tarti okunamadi, sure moduna geciliyor.")
        besle_sure(gram)
        return

    def eklenen(adet=3):
        d = ortalama_oku(adet)
        return None if d is None else (d - dara) / katsayi

    hedef = gram - PAY
    sonuc = "tamam"
    ac()
    t0 = son_ilerleme_zamani = time.monotonic()
    son_ilerleme_gram = 0.0
    try:
        while True:
            g = eklenen()
            simdi = time.monotonic()
            if g is not None:
                print(f"  {g:6.1f} g")
                if g >= hedef:
                    break
                if g - son_ilerleme_gram >= AKIS_ESIGI:
                    son_ilerleme_gram = g
                    son_ilerleme_zamani = simdi
            if simdi - son_ilerleme_zamani > AKIS_SURESI:
                sonuc = "mama akmiyor: hazne bos ya da boru tikali"
                break
            if simdi - t0 > MAX_SURE:
                sonuc = "sure doldu, guvenlik icin kapatildi"
                break
    finally:
        kapat()  # hata ya da Stop olsa bile kapak kapanir

    time.sleep(1.5)  # havadaki mama dussun
    son = eklenen(15)
    if son is not None:
        print(f"Bitti: {son:.1f} g eklendi (hedef {gram:.0f} g).")
    if sonuc != "tamam":
        print(f"UYARI: {sonuc}")


def akis_testi():
    print(f"Kabi bosalt. Kapak {AKIS_TEST_SN:.0f} sn acilacak...")
    time.sleep(2)
    ac()
    try:
        time.sleep(AKIS_TEST_SN)
    finally:
        kapat()
    print("Dokulen mamayi mutfak tartisinda tart.")
    print(f"SANIYEDE_GRAM = tartilan gram / {AKIS_TEST_SN:.0f}  -> koddaki degeri guncelle.")


try:
    kapat()
    if MOD == "akis_testi":
        akis_testi()
    else:
        katsayi = None
        if MOD in ("oto", "tarti"):
            katsayi = tarti_hazir_mi()
            if katsayi is None and MOD == "tarti":
                raise SystemExit("Tarti hazir degil. MOD = \"sure\" yap ya da tartiyi duzelt.")
        print("Mod:", "TARTI" if katsayi else "SURE")
        while True:
            yanit = input(f"\nKac gram mama? (Enter = {VARSAYILAN_GRAM}, cikis = q): ").strip()
            if yanit.lower() == "q":
                break
            try:
                gram = float(yanit.replace(",", ".")) if yanit else VARSAYILAN_GRAM
            except ValueError:
                print("Sadece rakam yaz.")
                continue
            if not 0 < gram <= 300:
                print("1 ile 300 gram arasi bir deger yaz.")
                continue
            if katsayi:
                besle_tarti(gram, katsayi)
            else:
                besle_sure(gram)
except KeyboardInterrupt:
    print("\nDurduruldu.")
finally:
    kapat()
    servo.close()
    lgpio.gpiochip_close(h)
