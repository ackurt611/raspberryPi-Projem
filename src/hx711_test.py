"""HX711 ham okuma testi — lgpio ile bit-bang.

DT = GPIO5, SCK = GPIO6. Kanal A, kazanç 128.
Not: Pi'de çalışan sürümün farklıysa bu dosyayı onunla değiştir.
"""
import time

import lgpio

DT = 5
SCK = 6

h = lgpio.gpiochip_open(0)
lgpio.gpio_claim_input(h, DT)
lgpio.gpio_claim_output(h, SCK, 0)


def hazir_mi():
    return lgpio.gpio_read(h, DT) == 0


def oku():
    while not hazir_mi():
        time.sleep(0.001)
    deger = 0
    for _ in range(24):
        lgpio.gpio_write(h, SCK, 1)
        lgpio.gpio_write(h, SCK, 0)
        deger = (deger << 1) | lgpio.gpio_read(h, DT)
    # 25. darbe: kanal A, kazanç 128
    lgpio.gpio_write(h, SCK, 1)
    lgpio.gpio_write(h, SCK, 0)
    if deger & 0x800000:  # 24 bit ikiye tümleyen
        deger -= 1 << 24
    return deger


if __name__ == "__main__":
    try:
        while True:
            print(oku())
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    finally:
        lgpio.gpiochip_close(h)
