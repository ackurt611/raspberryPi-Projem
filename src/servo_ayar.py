"""Kapak açılarını elle ayarlama ve mama akış testi.

Kullanım:
    python3 servo_ayar.py

Komutlar (sadece harf ve rakam, Pi klavyesiyle sorun çıkarmaz):
    85        servoyu 85 dereceye götür (0-180 arası herhangi bir sayı)
    k         şu anki açıyı KAPALI olarak işaretle
    a         şu anki açıyı AÇIK olarak işaretle
    t         işaretli açılarla aç-kapa testi
    d 2       kapağı 2 saniye aç, sonra kapat (mama akış / sızıntı testi)
    s         kaydet ve çık  (servo_ayar.json)
    q         kaydetmeden çık
"""
from kapak import Kapak, ayar_kaydet

YARDIM = """
Komutlar:  sayı = o açıya git | k = KAPALI işaretle | a = AÇIK işaretle
           t = aç-kapa testi  | d 2 = 2 sn aç-kapat | s = kaydet+çık | q = çık
"""


def main():
    kapak = Kapak()
    simdiki = kapak.kapali_aci
    print(f"Kayıtlı açılar -> KAPALI: {kapak.kapali_aci:.0f}°, AÇIK: {kapak.acik_aci:.0f}°")
    print("Kapak KAPALI konuma götürülüyor...")
    kapak.kapat()
    print(YARDIM)

    while True:
        try:
            komut = input(
                f"[şu an {simdiki:.0f}° | KAPALI {kapak.kapali_aci:.0f}° | "
                f"AÇIK {kapak.acik_aci:.0f}°] > "
            ).strip().lower()
        except EOFError:
            komut = "q"
        if not komut:
            continue
        parca = komut.split()

        if parca[0].isdigit():
            aci = int(parca[0])
            if not 0 <= aci <= 180:
                print("  0 ile 180 arasında bir sayı yaz.")
                continue
            kapak.git(aci)
            simdiki = aci
        elif parca[0] == "k":
            kapak.kapali_aci = simdiki
            print(f"  KAPALI = {simdiki:.0f}°")
        elif parca[0] == "a":
            kapak.acik_aci = simdiki
            print(f"  AÇIK = {simdiki:.0f}°")
        elif parca[0] == "t":
            print("  Açılıyor...")
            kapak.ac()
            input("  Açık konuma bak, Enter ile kapat...")
            kapak.kapat()
            simdiki = kapak.kapali_aci
            print("  Kapandı.")
        elif parca[0] == "d":
            try:
                sure = float(parca[1].replace(",", ".")) if len(parca) > 1 else 1.0
            except ValueError:
                print("  Örnek: d 2")
                continue
            sure = max(0.0, min(sure, 10.0))
            print(f"  {sure:.1f} sn açık kalacak...")
            kapak.git(kapak.acik_aci, bekle=max(0.6, sure))
            kapak.kapat()
            simdiki = kapak.kapali_aci
            print("  Kapandı.")
        elif parca[0] == "s":
            kapak.kapat()
            ayar_kaydet(kapak.kapali_aci, kapak.acik_aci)
            print(
                f"  Kaydedildi: KAPALI {kapak.kapali_aci:.0f}°, AÇIK {kapak.acik_aci:.0f}° "
                "(servo_ayar.json)"
            )
            break
        elif parca[0] == "q":
            kapak.kapat()
            print("  Kaydedilmeden çıkıldı.")
            break
        else:
            print(YARDIM)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nÇıkıldı (kaydedilmedi).")
