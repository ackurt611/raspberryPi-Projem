# Otomatik Kedi Mama Kabı — Proje Notları

## Donanım
- Raspberry Pi 3B+ (kullanıcı: yusuf, host: yusuf011173.local). Şifre bilinmiyor → sudo yok; erişim connect.raspberrypi.com (Screen sharing / Remote shell) üzerinden. Kod aktarımı: Pi'deki Chromium'da claude.ai açık, oradan kopyala → terminale Ctrl+Shift+V.
- Pi klavye düzeni Türkçe klavyeyle uyuşmuyor (@ gibi karakterler farklı çıkıyor).
- gpiozero + lgpio kurulu (sudo gerekmedi).
- Servo: EMAX ES08MA II (metal dişli mikro servo)
- Load cell: 5 kg bar tipi, akrilik tartı kiti ile (delikler hazır, plastik perçin ayaklar)
- HX711 amplifikatör kartı (yeşil, 4 pin: GND DT SCK VCC)
- Gövde: beyaz sunta, arka panel + delikli üst raf + taban

## Mekanik yerleşim
- Üst raf: deliğin üstünde hazne (aday: geniş ağızlı plastik kavanoz ters, kapağına 3,5–4 cm delik; alternatif pet şişe / tahıl dispenseri)
- Servo CE yazan düz yüzüyle rafın altına yapışacak, kol aşağı bakıyor. Mil merkezi deliğin merkezinden 5 cm uzakta; servonun milli ucu deliğe bakıyor
- Kapak plakası (koli bandıyla kaplı karton) servo koluna bağlı, yatay döner; mil merkezinden plaka merkezine 5 cm (kabul aralığı 4,5–6 cm), boru çapı + 2 cm genişlik. Plaka kolun üstüne yapıştırılır
- Kol uzunluğu gerekçesi: kısa kol daha az esner (esneme ∝ L³) ve servodan daha az tork ister. Alt sınır: 90° dönüşte plakanın boruyu tamamen açması için (boru yarıçapı + plaka yarı genişliği) / 1,41 ≈ 3,5 cm (Ø4 boru, 6 cm plaka), montaj payıyla 4,5 cm
- Delikten aşağı boru (aday: kağıt havlu rulosu ~4 cm veya Ø40 PVC); borunun ucu plakanın 2–3 mm üstünde
- Taban: deliğin tam altında akrilik tartı + mama kabı (sığ, çelik önerildi); tartı en son, boru konumuna göre sabitlenecek
- Arka panelin arkası: Raspberry Pi + HX711

## Servo ayarı (test edildi ✓)
- KAPALI = 90°
- AÇIK = 0° (plakayı sola, montaj yönünde)
- gpiozero AngularServo(18, min_angle=0, max_angle=180, min_pulse_width=0.0005, max_pulse_width=0.0025, initial_angle=None); hareket sonrası detach() ile titreme önleniyor

## HX711 durumu
- Pi ↔ HX711 haberleşme çalışıyor (lgpio ile bit-bang okuma, hx711_test.py). Boşta gürültü ~±20 birim.
- Load cell sinyali gelmiyordu: kırmızı kablonun (E+) lehimi kopuk çıktı → yeniden lehimlenmesi gerekiyor.
- Kablolar: kırmızı E+, siyah E−, beyaz A+, yeşil A− (beyaz/yeşil standarttan ters → işaret kodda düzeltilecek)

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

## Yapım sırası
1. Masada elektronik test — servo ✓, HX711 haberleşme ✓, load cell E+ lehimi yenilenecek
2. Tartı montajı ✓ (perçin ayaklar sabitlenecek)
3. Servo ve kapak
4. Hazne ve oluk
5. Pi + HX711 arka panele
6. Kalibrasyon (1 kg paket) ve ana kod
