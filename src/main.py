"""Besleme: kaptaki mama hedef gramaja ulaşana kadar kapağı açık tutar.

Kullanım:
    python3 main.py              -> hedef 40 g
    python3 main.py 60           -> hedef 60 g
    python3 main.py 60 --pay 5   -> kapak, hedefe 5 g kala kapanır

Kapak kapandıktan sonra havadaki mama da kaba düşer; --pay bu farkı karşılar.
Denemelerde kap hedefi aşıyorsa --pay'i artır, eksik kalıyorsa azalt.
Her besleme besleme_gunlugu.csv dosyasına yazılır.
"""
import argparse
import os
import signal
import sys
import time
from time import sleep

from gpiozero import AngularServo

from tarti import Tarti, TartiHatasi

SERVO_PIN = 18
KAPALI = 90
ACIK = 0
GUNLUK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "besleme_gunlugu.csv")


class Kapak:
    def __init__(self, pin=SERVO_PIN):
        self.servo = AngularServo(
            pin,
            min_angle=0,
            max_angle=180,
            min_pulse_width=0.0005,
            max_pulse_width=0.0025,
            initial_angle=None,
        )

    def _git(self, aci, bekle=0.6):
        self.servo.angle = aci
        sleep(bekle)
        self.servo.detach()  # titremeyi önler

    def ac(self):
        self._git(ACIK)

    def kapat(self):
        self._git(KAPALI)


def gunluge_yaz(baslangic, bitis, hedef, sonuc):
    yeni = not os.path.exists(GUNLUK)
    with open(GUNLUK, "a", encoding="utf-8") as f:
        if yeni:
            f.write("tarih,baslangic_g,bitis_g,hedef_g,sonuc\n")
        f.write(
            f"{time.strftime('%Y-%m-%d %H:%M:%S')},"
            f"{baslangic:.1f},{bitis:.1f},{hedef:.0f},{sonuc}\n"
        )


def besle(tarti, kapak, hedef, pay, tolerans, max_sure, akis_suresi, akis_esigi):
    """Kapağı açar, hedefe ulaşınca kapatır. Sonuç metnini döner."""
    kapak.kapat()  # başlangıçta kapağın kapalı olduğundan emin ol
    baslangic = tarti.gram(15)
    print(f"Kaptaki mama: {baslangic:.1f} g, hedef: {hedef:.0f} g")

    # Kapak bir kez açılınca bile birkaç gram düşer; hedefe çok yakınsa hiç açma.
    if baslangic >= hedef - tolerans:
        print("Kapta zaten yeterli mama var, kapak açılmadı.")
        return baslangic, baslangic, "yeterli"

    sonuc = "tamam"
    kapak.ac()
    t0 = time.monotonic()
    son_ilerleme_zamani = t0
    son_ilerleme_gram = baslangic
    try:
        while True:
            g = tarti.gram(3)
            simdi = time.monotonic()
            print(f"  {g:6.1f} g", end="\r", flush=True)

            if g >= hedef - pay:
                break
            if g - son_ilerleme_gram >= akis_esigi:
                son_ilerleme_gram = g
                son_ilerleme_zamani = simdi
            elif simdi - son_ilerleme_zamani > akis_suresi:
                sonuc = "akis_yok"
                print(f"\n{akis_suresi:.0f} sn'dir mama akmıyor: hazne boş ya da boru tıkalı.")
                break
            if simdi - t0 > max_sure:
                sonuc = "zaman_asimi"
                print(f"\n{max_sure:.0f} sn doldu, güvenlik için kapatılıyor.")
                break
    finally:
        kapak.kapat()  # hata ya da Ctrl+C olsa bile kapak kapanır

    sleep(1.5)  # havadaki mama düşsün, tartı otursun
    bitis = tarti.gram(15)
    print(f"\nBitti: {bitis:.1f} g (hedef {hedef:.0f} g, sapma {bitis - hedef:+.1f} g)")
    return baslangic, bitis, sonuc


def main():
    p = argparse.ArgumentParser(description="Otomatik kedi mama kabı — besleme")
    p.add_argument("hedef", nargs="?", type=float, default=40, help="hedef gram (varsayılan 40)")
    p.add_argument("--pay", type=float, default=3, help="hedefe kaç gram kala kapansın (varsayılan 3)")
    p.add_argument("--tolerans", type=float, default=5, help="hedefe bu kadar yakınsa kapağı hiç açma")
    p.add_argument("--max-sure", type=float, default=20, help="kapağın en uzun açık kalma süresi, sn")
    p.add_argument("--akis-suresi", type=float, default=5, help="bu kadar sn artış yoksa dur")
    p.add_argument("--akis-esigi", type=float, default=2, help="artış sayılacak en az gram")
    a = p.parse_args()

    # cron/kill ile durdurulursa da finally çalışsın, kapak kapansın
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))

    kapak = Kapak()
    try:
        with Tarti() as tarti:
            if not tarti.kalibre:
                print("Kalibrasyon yok. Önce: python3 kalibrasyon.py")
                return 1
            baslangic, bitis, sonuc = besle(
                tarti, kapak, a.hedef, a.pay, a.tolerans, a.max_sure, a.akis_suresi, a.akis_esigi
            )
            gunluge_yaz(baslangic, bitis, a.hedef, sonuc)
            return 0 if sonuc in ("tamam", "yeterli") else 2
    except TartiHatasi as e:
        kapak.kapat()
        print(f"HATA: {e}")
        return 1
    except KeyboardInterrupt:
        print("\nDurduruldu.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
