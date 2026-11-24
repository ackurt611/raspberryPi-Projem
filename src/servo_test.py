"""Servo aç/kapa testi — EMAX ES08MA II, GPIO18.

KAPALI = 90°, AÇIK = 0°. Hareketten sonra detach() ile titreme önlenir.
"""
from time import sleep

from gpiozero import AngularServo

SERVO_PIN = 18
KAPALI = 90
ACIK = 0

servo = AngularServo(
    SERVO_PIN,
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


if __name__ == "__main__":
    print("Kapatılıyor...")
    git(KAPALI)
    sleep(1)
    print("Açılıyor...")
    git(ACIK)
    sleep(2)
    print("Kapatılıyor...")
    git(KAPALI)
    print("Bitti.")
