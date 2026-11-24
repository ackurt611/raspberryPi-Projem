"""Servo açı ayarı — montajdan sonra kapak plakasını hizalamak için.

Açı yaz (0-180) ve Enter'a bas, servo oraya gider.
k = KAPALI (90°), a = AÇIK (0°), q = çıkış.
"""
from time import sleep

from gpiozero import AngularServo

KAPALI = 90
ACIK = 0

servo = AngularServo(
    18,
    min_angle=0,
    max_angle=180,
    min_pulse_width=0.0005,
    max_pulse_width=0.0025,
    initial_angle=None,
)


def git(aci, bekle=0.6):
    servo.angle = aci
    sleep(bekle)
    servo.detach()


print("Aci gir (0-180). k = kapali, a = acik, q = cikis")
while True:
    giris = input("> ").strip().lower()
    if giris == "q":
        break
    if giris == "k":
        giris = str(KAPALI)
    elif giris == "a":
        giris = str(ACIK)
    try:
        aci = float(giris)
    except ValueError:
        print("Sayi gir")
        continue
    if not 0 <= aci <= 180:
        print("0-180 arasi olmali")
        continue
    git(aci)
    print(f"{aci:g} derece")

servo.close()
