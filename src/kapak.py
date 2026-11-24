"""Servo kapak kontrolü — EMAX ES08MA II, GPIO18.

Kapalı/açık açıları servo_ayar.json'dan okunur (servo_ayar.py ile ayarlanır).
Dosya yoksa varsayılan: KAPALI = 90°, AÇIK = 0°.
Her hareketten sonra detach() ile titreme önlenir.
"""
import json
import os
from time import sleep

from gpiozero import AngularServo

SERVO_PIN = 18
AYAR_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "servo_ayar.json")
VARSAYILAN = {"kapali": 90, "acik": 0}


def ayar_yukle():
    try:
        with open(AYAR_DOSYASI, encoding="utf-8") as f:
            veri = json.load(f)
        ayar = {k: float(veri[k]) for k in VARSAYILAN}
        if all(0 <= v <= 180 for v in ayar.values()):
            return ayar
    except (OSError, KeyError, ValueError, TypeError):
        pass
    return dict(VARSAYILAN)


def ayar_kaydet(kapali, acik):
    with open(AYAR_DOSYASI, "w", encoding="utf-8") as f:
        json.dump({"kapali": kapali, "acik": acik}, f, indent=2)


class Kapak:
    def __init__(self, pin=SERVO_PIN):
        ayar = ayar_yukle()
        self.kapali_aci = ayar["kapali"]
        self.acik_aci = ayar["acik"]
        self.servo = AngularServo(
            pin,
            min_angle=0,
            max_angle=180,
            min_pulse_width=0.0005,
            max_pulse_width=0.0025,
            initial_angle=None,
        )

    def git(self, aci, bekle=0.6):
        aci = max(0, min(180, aci))
        self.servo.angle = aci
        sleep(bekle)
        self.servo.detach()  # titremeyi önler

    def ac(self):
        self.git(self.acik_aci)

    def kapat(self):
        self.git(self.kapali_aci)
