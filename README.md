# Otomatik Kedi Mama Kabı (Raspberry Pi 3B+)

Dönem ödevi: Raspberry Pi 3B+ ile, servo kapaklı hazneden mama döken ve tartıyla kaptaki mamayı ölçen otomatik kedi mama kabı.

## Nasıl çalışır
1. Üst raftaki hazneden bir boru aşağı iner; borunun ucunu servoya bağlı bir kapak plakası kapatır.
2. Servo plakayı çevirince mama, borudan alttaki kaba akar.
3. Kabın altındaki load cell + HX711 kaptaki mamayı tartar; hedef gramaja ulaşınca servo kapağı kapatır.

## Donanım
| Parça | Model / Not |
|---|---|
| Bilgisayar | Raspberry Pi 3B+ |
| Servo | EMAX ES08MA II (metal dişli mikro servo) |
| Tartı | 5 kg bar tipi load cell + akrilik tartı kiti |
| Amplifikatör | HX711 (GND, DT, SCK, VCC) |
| Gövde | Beyaz sunta: arka panel, delikli üst raf, taban |

## Bağlantılar
| Bileşen | Raspberry Pi |
|---|---|
| HX711 VCC | 3.3V (pin 1) |
| HX711 GND | GND (pin 6) |
| HX711 DT | GPIO5 (pin 29) |
| HX711 SCK | GPIO6 (pin 31) |
| Servo kahverengi | GND (pin 9) |
| Servo kırmızı | 5V (pin 2) |
| Servo turuncu | GPIO18 (pin 12) |

Load cell → HX711 (kart üstünde yukarıdan aşağı E+, E−, A−, A+, B−, B+): kırmızı E+, siyah E−, beyaz A−, yeşil A+; B boş. Yük konunca ham değer eksi yönde geldiği için kodda işaret çevriliyor (`TERS = True`).

## Durum
Ayrıntılı ilerleme: [docs/ilerleme.md](docs/ilerleme.md) · Teknik notlar: [docs/proje-notlari.md](docs/proje-notlari.md)

- [x] Servo testi (kapalı 90°, açık 0°)
- [x] Pi ↔ HX711 haberleşmesi
- [x] Load cell E+ (kırmızı) kablosunun yeniden lehimlenmesi
- [x] Tartının ağırlık okuduğunun doğrulanması (`src/tarti_test.py`)
- [x] Load cell E+ (kırmızı) kablosunu tekrar lehimleme (14 Aralık; sabitleme yapılacak)
- [x] Tartı montajı (perçin ayaklar sabitlenecek)
- [x] Servo ve kapak montajı (kapalı 90°, açık 0° doğrulandı)
- [x] Hazne ve boru (ağız ayarlandı)
- [ ] Pi + HX711'in arka panele montajı
- [x] Yeni load cell (5 kg) ve yeniden kalibrasyon (katsayı 418,46; 15 Aralık)
- [x] Ana kod: saatli besleme (`src/besleme.py`; ilk Pi denemesi 15 Aralık, darbeli doldurmaya geçildi)
- [x] Demo videosu (15 Aralık, CapCut'ta birleştirildi)
- [x] Sunum akışı (`docs/sunum-akisi.md`)
- [ ] Pi açılınca otomatik başlatma (kod hazır: `besleme.py --oto` + crontab `@reboot`; Pi'ye sunumdan sonra kurulacak)
- [ ] Canlı sunum (16 Aralık)

## Klasörler
- `src/` — Pi'de çalışan Python kodları
- `docs/` — notlar, ilerleme günlüğü, fotoğraflar
