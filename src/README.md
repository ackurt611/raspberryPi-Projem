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
- `besleme.py` — tek dosyalık ana program (Thonny'de Run). Belirli saatlerde (`BESLEME_SAATLERI`, varsayılan 08:00, 17:00 ve 00:00) kabı tartar; mama `ALT_SINIR`'ın (15 g) altındaysa kabı `UST_HEDEF`'e (20 g) kadar doldurur, değilse dokunmaz. Başlarken boş kap tartıya konup dara alınır; `BASLARKEN_KONTROL = True` ile açılışta hemen bir kontrol yapar (sunum için). Güvenlik: kap kaldırılırsa kapak hemen kapanır, mama akmazsa (hazne boş) uyarır, kapak en fazla 20 sn açık kalır. Her kontrol `~/besleme_gunlugu.csv`'ye yazılır.
- Tartı bozuksa `MOD = "sure"`: aynı saatlerde kapak süreyle açılır (`SANIYEDE_GRAM`, `MOD = "akis_testi"` ile ölçülür).
