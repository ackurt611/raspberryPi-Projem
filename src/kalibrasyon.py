"""Tartı kalibrasyonu: boş kap ile sıfır noktası, bilinen ağırlıkla ölçek katsayısı.

Kullanım:
    python3 kalibrasyon.py

Sonuç src/kalibrasyon.json dosyasına yazılır; main.py ve tarti.py bunu okur.
Mama kabı kalibrasyon sırasında tartının üstünde olmalı (ağırlığı sıfıra dahil edilir).
"""
import statistics

from tarti import DOYGUN, Tarti, TartiHatasi

ORNEK = 30  # her adımda alınacak okuma sayısı


def olc(t, aciklama):
    print(f"  Ölçülüyor ({aciklama})...")
    tekil = [t.ham_oku() for _ in range(10)]
    ortalama = t.ortalama_ham(ORNEK)
    gurultu = statistics.pstdev(tekil)
    print(f"  Ham ortalama: {ortalama:.0f}   gürültü (std): {gurultu:.0f}")
    if abs(ortalama) >= DOYGUN - 1:
        raise TartiHatasi(
            "Okuma doygunlukta: load cell sinyali gelmiyor. "
            "E+/E-/A+/A- lehimlerini kontrol et."
        )
    return ortalama


def main():
    with Tarti() as t:
        print("=== Tartı kalibrasyonu ===\n")
        input("1) Mama kabını tartıya koy, İÇİ BOŞ olsun. Hazırsa Enter...")
        ofset = olc(t, "boş kap")

        print()
        giris = input("2) Bilinen ağırlık kaç gram? [1000]: ").strip()
        agirlik = float(giris.replace(",", ".")) if giris else 1000.0
        input(f"   {agirlik:.0f} g'ı kabın içine/üstüne koy. Hazırsa Enter...")
        yuklu = olc(t, f"{agirlik:.0f} g")

        olcek = (yuklu - ofset) / agirlik
        print(f"\nÖlçek katsayısı: {olcek:.2f} birim/gram")

        if abs(olcek) < 5:
            raise TartiHatasi(
                "Ağırlık konunca değer neredeyse değişmedi. "
                "Load cell sinyali gelmiyor olabilir (E+ lehimi?)."
            )
        if olcek < 0:
            print(
                "Not: katsayı negatif çıktı; A+/A- kabloları düzeltilmiş olabilir.\n"
                "     Gram hesabı yine doğru çalışır, ama tarti.py'deki işaret\n"
                "     çevirmesi artık gereksiz olabilir."
            )

        t.kalibrasyonu_kaydet(ofset, olcek)
        print("Kaydedildi: kalibrasyon.json\n")

        input("3) Kontrol: ağırlık hâlâ üstündeyken Enter...")
        print(f"   Okunan: {t.gram(ORNEK):.1f} g (beklenen {agirlik:.0f} g)")
        input("   Ağırlığı kaldır, Enter...")
        print(f"   Okunan: {t.gram(ORNEK):.1f} g (beklenen 0 g)")


if __name__ == "__main__":
    try:
        main()
    except TartiHatasi as e:
        print(f"\nHATA: {e}")
        raise SystemExit(1)
    except KeyboardInterrupt:
        print("\nİptal edildi, kalibrasyon kaydedilmedi.")
