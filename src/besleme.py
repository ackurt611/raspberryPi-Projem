#!/usr/bin/env python3
"""Otomatik kedi mama kabi - ana program (tek dosya, Thonny'de Run).

MOD = "saatli" (asil mod):
  BESLEME_SAATLERI'nde kap tartilir. Mama ALT_SINIR'in altindaysa kap
  UST_HEDEF'e kadar doldurulur, degilse dokunulmaz. DOLDURMA = "tek": kapak bir
  kez acilir, tarti surekli izlenir, hedefe KAPAT_PAYI kala yavasca kapanir; eksik
  kalirsa en fazla MAX_EK_DOZ kisa dozla tamamlanir. DOLDURMA = "darbeli": kapak
  DOZ_SN kadar acilip kapanir, mama oturunca tartilir, hedefe kadar tekrarlanir.
  Baslarken BOS kap tartiya konup dara alinir (~/tarti_dara.txt'ye kaydedilir);
  program acik kaldigi surece calisir.
  "python3 besleme.py --oto": Enter beklemez, kayitli darayi kullanir. Pi acilinca
  crontab'daki @reboot satiri bunu calistirir, cikti ~/besleme_cikti.log'a yazilir.
MOD = "sure" (yedek, tarti bozuksa):
  Ayni saatlerde kapak VARSAYILAN_GRAM / SANIYEDE_GRAM saniye acik kalir.
MOD = "akis_testi":
  Kapak AKIS_TEST_SN saniye acilir; dokulen mamayi mutfak tartisinda tart,
  gram / AKIS_TEST_SN = SANIYEDE_GRAM.
Durdurmak icin Ctrl+C. Kapak acik kalirsa aci.py ile 90 yaz.
"""
import datetime
import os
import signal
import statistics
import sys
import time

import lgpio
from gpiozero import AngularServo

# ---------------- AYARLAR ----------------
MOD = "saatli"         # "saatli", "sure" veya "akis_testi"

BESLEME_SAATLERI = ["08:00", "17:00", "00:00"]  # kontrol saatleri (SS:DD)
BASLARKEN_KONTROL = True  # program baslayinca hemen bir kontrol yapsin (sunum icin)

ALT_SINIR = 15         # kontrol aninda mama bu gramin altindaysa doldur
UST_HEDEF = 20         # kabi bu grama kadar doldur (ogun basina ~20 g, gunde en fazla ~60 g)
PAY = 2                # hedefe bu kadar gram kala dur (son doz biraz asabilir)
KAP_YOK_ESIGI = -15    # bundan dusuk okuma = kap tartidan kaldirilmis, dokme!
GECIKME_DK = 60        # kontrol yapilamazsa (kap yok vb.) kac dakika tekrar denensin

DOLDURMA = "tek"       # "tek" (bir kez acilir, az sacar) veya "darbeli" (kisa dozlar)
KAPAT_PAYI = 10        # tek: hedefe bu kadar gram kala kapanmaya basla (borudaki mama icin)
AKIS_SURESI = 3        # tek: bu kadar sn mama artmazsa hazne bos say
MAX_EK_DOZ = 2         # tek: eksik kalirsa en fazla kac kisa doz eklensin
TAMAMLA_PAYI = 4       # tek: hedefin bu kadar altinda kalirsa kisa doz ekle

DOZ_SN = 0.05          # her dozda kapak kac sn acik kalsin (doz cok buyukse azalt)
YAVAS_KAPANMA_SN = 0.3  # kapak bu surede adim adim kapanir (mamayi savurmasin)
OTURMA_SN = 1.0        # dozdan sonra mamanin dusup tartinin durmasi icin bekleme
MAX_DOZ = 25           # darbeli: en fazla kac doz (guvenlik)
BOS_DOZ = 5            # darbeli: art arda bu kadar dozda mama artmazsa hazne bos say
DOZ_ESIGI = 0.5        # artis sayilacak en az gram
MAX_SURE = 20          # kapak en fazla kac saniye acik kalsin (guvenlik)

VARSAYILAN_GRAM = 20   # sure modu: her saatte dokulecek yaklasik miktar
SANIYEDE_GRAM = 15.0   # sure modu: akis_testi ile olcup buraya yaz
AKIS_TEST_SN = 2.0

SERVO_PIN = 18
KAPALI = 90
ACIK = 60             # yari acik: mama daha yavas akar, az sacar (tam acik = 0)

DT = 5                 # HX711 DT  -> GPIO5 (pin 29)
SCK = 6                # HX711 SCK -> GPIO6 (pin 31)
TERS = True            # yuk konunca ham deger eksi yonde geliyor
KATSAYI_DOSYASI = os.path.expanduser("~/tarti_katsayi.txt")
GUNLUK = os.path.expanduser("~/besleme_gunlugu.csv")
DARA_DOSYASI = os.path.expanduser("~/tarti_dara.txt")  # bos kabin ham degeri
OTOMATIK = "--oto" in sys.argv  # Pi acilinca kendiliginden baslatildiysa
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


def gunluge_yaz(once, sonra, sonuc):
    yeni = not os.path.exists(GUNLUK)
    with open(GUNLUK, "a") as f:
        if yeni:
            f.write("tarih,once_g,sonra_g,sonuc\n")
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')},{once:.1f},{sonra:.1f},{sonuc}\n")


def yavas_kapat():
    """Kapagi adim adim kapatir, dusen mamayi savurmaz."""
    for a in range(ACIK, KAPALI + 1, 10):
        servo.angle = a
        time.sleep(YAVAS_KAPANMA_SN / 10)
    servo_git(KAPALI, 0.3)


def doz_ver():
    """Kapagi DOZ_SN kadar acip kapatir (bir avuc mama)."""
    try:
        servo.angle = ACIK
        time.sleep(DOZ_SN)
    finally:
        yavas_kapat()


def doldur(gram_oku, once):
    if DOLDURMA == "darbeli":
        doldur_darbeli(gram_oku, once)
    else:
        doldur_tek(gram_oku, once)


def doldur_tek(gram_oku, once):
    """Kapak bir kez acilir, tarti izlenir, hedefe yaklasinca yavasca kapanir."""
    print(f">>> Kapta {once:.1f} g var, {UST_HEDEF} g'a dolduruluyor...")
    sonuc = "dolduruldu"
    t0 = son_artis_zamani = time.monotonic()
    son_artis_gram = once
    g_kapanma = once
    try:
        servo.angle = ACIK
        while True:
            g = gram_oku(1)
            simdi = time.monotonic()
            if g is not None:
                g_kapanma = g
                if g < KAP_YOK_ESIGI:
                    sonuc = "kap_kaldirildi"
                    break
                if g >= UST_HEDEF - KAPAT_PAYI:
                    break
                if g - son_artis_gram >= 1:
                    son_artis_gram = g
                    son_artis_zamani = simdi
            if simdi - son_artis_zamani > AKIS_SURESI:
                sonuc = "hazne_bos"
                break
            if simdi - t0 > MAX_SURE:
                sonuc = "zaman_asimi"
                break
    finally:
        yavas_kapat()  # hata olsa bile kapak kapanir
    time.sleep(OTURMA_SN + 0.5)  # borudaki ve havadaki mama dussun
    sonra = gram_oku(15)
    if sonra is not None:
        print(f"    kapanirken {g_kapanma:.1f} g, mama oturunca {sonra:.1f} g "
              f"(sonradan dusen: {sonra - g_kapanma:.1f} g)")
    ek = 0
    artti = False
    while (sonuc == "dolduruldu" and sonra is not None and ek < MAX_EK_DOZ
           and KAP_YOK_ESIGI <= sonra < UST_HEDEF - TAMAMLA_PAYI):
        ek += 1
        doz_ver()
        time.sleep(OTURMA_SN)
        yeni = gram_oku(10)
        if yeni is not None:
            print(f"    ek doz {ek} -> {yeni:6.1f} g")
            artti = artti or yeni - sonra >= DOZ_ESIGI
            sonra = yeni
    if sonra is not None and sonra < KAP_YOK_ESIGI:
        sonuc = "kap_kaldirildi"
    elif ek and not artti and sonra < UST_HEDEF - TAMAMLA_PAYI:
        sonuc = "hazne_bos"
    doldurma_sonu(once, sonra, sonuc)


def doldur_darbeli(gram_oku, once):
    """Darbeli doldurma: doz ver, tart, UST_HEDEF'e ulasana kadar tekrarla."""
    print(f">>> Kapta {once:.1f} g var, {UST_HEDEF} g'a dolduruluyor...")
    sonuc = "doz_siniri"
    g = once
    artmayan = 0
    try:
        for doz in range(1, MAX_DOZ + 1):
            doz_ver()
            time.sleep(OTURMA_SN)
            okunan = gram_oku(5)
            if okunan is None:
                continue
            print(f"    {doz}. doz -> {okunan:6.1f} g")
            if okunan < KAP_YOK_ESIGI:
                sonuc = "kap_kaldirildi"
                break
            artmayan = artmayan + 1 if okunan - g < DOZ_ESIGI else 0
            g = okunan
            if g >= UST_HEDEF - PAY:
                sonuc = "dolduruldu"
                break
            if artmayan >= BOS_DOZ:
                sonuc = "hazne_bos"
                break
    finally:
        kapat()  # hata olsa bile kapak kapanir
    doldurma_sonu(once, gram_oku(15), sonuc)


def doldurma_sonu(once, sonra, sonuc):
    sonra = once if sonra is None else sonra
    print(f"<<< Kapak kapandi. Kapta {sonra:.1f} g var.")
    if sonuc == "hazne_bos":
        print("UYARI: Mama akmiyor. Hazne bos ya da boru tikali.")
    elif sonuc == "kap_kaldirildi":
        print("UYARI: Kap kaldirildi, kapak hemen kapatildi.")
    elif sonuc == "doz_siniri":
        print(f"UYARI: {MAX_DOZ} dozda hedefe ulasilamadi, guvenlik icin durduruldu.")
    elif sonuc == "zaman_asimi":
        print(f"UYARI: {MAX_SURE} sn doldu, guvenlik icin kapak kapatildi.")
    gunluge_yaz(once, sonra, sonuc)


def tarti_kontrol_hazirla():
    """Dara alir; saatte cagrilacak kontrol fonksiyonunu ve tartma fonksiyonunu doner."""
    katsayi = katsayi_oku()
    if katsayi is None:
        raise SystemExit("Gecerli tarti katsayisi yok: once ayar.py ile kalibrasyon yap.\n"
                         "Tarti bozuksa MOD = \"sure\" yap.")
    if OTOMATIK:
        # Pi acilinca kimse Enter'a basamaz: son elle alinan dara kullanilir.
        try:
            with open(DARA_DOSYASI) as f:
                dara = float(f.read().strip())
        except (OSError, ValueError):
            raise SystemExit("Kayitli dara yok: besleme.py'yi bir kez elle calistir (bos kapla).")
        print(f"[{datetime.datetime.now():%d.%m %H:%M}] Otomatik basladi, kayitli dara kullaniliyor.")
    else:
        input("BOS mama kabini tartinin ortasina koy, sonra Enter'a bas...")
        print("Dara aliniyor, dokunma...")
        dara = ortalama_oku(30)
        if dara is None:
            raise SystemExit("HX711'den veri gelmiyor: baglantilari kontrol et.")
        with open(DARA_DOSYASI, "w") as f:
            f.write(f"{dara}\n")
        print("Dara kaydedildi (Pi acilinca otomatik baslatma bunu kullanir).")

    def gram_oku(adet=10):
        d = ortalama_oku(adet)
        return None if d is None else (d - dara) / katsayi

    def kontrol():
        """True: kontrol yapildi. False: yapilamadi, sonra tekrar denenecek."""
        g = gram_oku(20)
        if g is None:
            print("Tarti okunamadi, tekrar denenecek.")
            return False
        if g < KAP_YOK_ESIGI:
            print("Kap tartida degil, mama dokulmedi. Kabi geri koy, tekrar denenecek.")
            return False
        if g < ALT_SINIR:
            doldur(gram_oku, g)
        else:
            print(f"Kapta {g:.1f} g var (sinir {ALT_SINIR} g), mama eklenmedi.")
            gunluge_yaz(g, g, "yeterli")
        return True

    return kontrol, gram_oku


def sure_kontrol():
    sure = min(VARSAYILAN_GRAM / SANIYEDE_GRAM, MAX_SURE)
    print(f">>> [sure modu] Kapak {sure:.1f} sn acik kalacak (~{VARSAYILAN_GRAM} g).")
    ac()
    try:
        time.sleep(sure)
    finally:
        kapat()
    print("<<< Kapak kapandi.")
    return True


def saat_zamani(gun, saat):
    ss, dd = (int(x) for x in saat.split(":"))
    return datetime.datetime.combine(gun, datetime.time(ss, dd))


def sonraki_kontrol(simdi, yapilanlar):
    adaylar = []
    for ek_gun in (0, 1):
        gun = simdi.date() + datetime.timedelta(days=ek_gun)
        for s in BESLEME_SAATLERI:
            t = saat_zamani(gun, s)
            if t > simdi and (gun, s) not in yapilanlar:
                adaylar.append(t)
    if not adaylar:
        return "-"
    t = min(adaylar)
    return t.strftime("%H:%M") + (" (yarin)" if t.date() > simdi.date() else "")


def zamanlayici(kontrol, gram_oku=None):
    yapilanlar = set()       # (gun, saat) ciftleri
    son_deneme = {}          # basarisiz denemeleri dakikada bire sinirla
    simdi = datetime.datetime.now()
    if BASLARKEN_KONTROL:
        print("\nBaslangic kontrolu:")
        if kontrol():
            # su an zaten bir saat araligindaysak onu tekrar yapma
            for s in BESLEME_SAATLERI:
                t = saat_zamani(simdi.date(), s)
                if t <= simdi < t + datetime.timedelta(minutes=GECIKME_DK):
                    yapilanlar.add((simdi.date(), s))
    print(f"\nKontrol saatleri: {', '.join(BESLEME_SAATLERI)}. Durdurmak icin Ctrl+C.")
    son_durum = 0.0
    while True:
        simdi = datetime.datetime.now()
        for s in BESLEME_SAATLERI:
            anahtar = (simdi.date(), s)
            t = saat_zamani(simdi.date(), s)
            if anahtar in yapilanlar or not (t <= simdi < t + datetime.timedelta(minutes=GECIKME_DK)):
                continue
            if time.monotonic() - son_deneme.get(anahtar, -1e9) < 60:
                continue
            print(f"\n[{simdi:%H:%M}] {s} kontrolu:")
            son_deneme[anahtar] = time.monotonic()
            if kontrol():
                yapilanlar.add(anahtar)
                son_durum = 0.0
        if time.monotonic() - son_durum >= 60:
            durum = f"[{simdi:%H:%M}] Sonraki kontrol: {sonraki_kontrol(simdi, yapilanlar)}"
            if gram_oku is not None:
                g = gram_oku(5)
                if g is not None:
                    durum += f" | Kapta: {g:.1f} g"
            print(durum)
            son_durum = time.monotonic()
        time.sleep(5)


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


def _durdur(*_):
    raise KeyboardInterrupt  # pkill ile durdurulunca da kapak kapansin


signal.signal(signal.SIGTERM, _durdur)

try:
    kapat()
    if MOD == "saatli":
        zamanlayici(*tarti_kontrol_hazirla())
    elif MOD == "sure":
        zamanlayici(sure_kontrol)
    elif MOD == "akis_testi":
        akis_testi()
    else:
        print('MOD "saatli", "sure" ya da "akis_testi" olmali.')
except KeyboardInterrupt:
    print("\nDurduruldu.")
finally:
    kapat()
    servo.close()
    lgpio.gpiochip_close(h)
