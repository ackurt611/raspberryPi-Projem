# Kodlar

Repoda olanlar:
- `tarti_test.py` — dara alır, tartıdaki ağırlık farkını canlı gösterir (1 kg ile ölçek katsayısı bulunur)

Pi'de olup henüz eklenmeyenler:
- `servo_test.py` — servo aç/kapa testi
- `hx711_test.py` — HX711 ham değer okuma (lgpio bit-bang)

- `kalibrasyon.py` — bilinen ağırlıkla ölçek katsayısını bulur, ~/tarti_katsayi.txt'ye kaydeder, canlı gram gösterir

Planlanan:
- `main.py` — hedef gramaja kadar mama dökme

Ana program:
- `besleme.py` — tek dosyalık besleme programı (Thonny'de Run). Tartı çalışıyorsa istenen gramı tartarak döker, çalışmıyorsa süreyle döker (`SANIYEDE_GRAM`, `MOD = "akis_testi"` ile ölçülür).
