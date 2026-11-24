# Donanım ve Mekanik Yerleşim

## Parçalar
- **Raspberry Pi 3B+**: erişim connect.raspberrypi.com (Screen sharing / Remote shell) üzerinden.
- **Servo:** EMAX ES08MA II (metal dişli mikro servo)
- **Load cell:** 5 kg bar tipi, akrilik tartı kiti ile (delikler hazır, plastik perçin ayaklar)
- **HX711:** yeşil kart, 4 pin (GND, DT, SCK, VCC)
- **Gövde:** beyaz sunta; arka panel, delikli üst raf, taban

## Mekanik yerleşim
- **Üst raf:** deliğin üstünde hazne: şeffaf ölçü kabı (~500 ml) + mavi protein hunisi.
  Huninin dişli ucu delikten aşağı iniyor, ucuna beyaz boru parçası geçirilerek uzatıldı.
  Sabitleme (vida yok): huni tabanı rafa çift taraflı montaj bandı/sıcak silikonla,
  kap arka panele yapışkanlı cırt bantla.
- **Servo:** "CE" yazan düz yüzüyle rafın altına yapışacak, kolu aşağı bakacak.
- **Kapak plakası:** (karton denendi, esniyor → sert plastik/cetvel olacak), servo koluna bağlı, yatay döner.
  Milden 7–8 cm uzaklıkta, genişliği boru çapı + 2 cm.
- **Boru:** delikten aşağı (aday: kağıt havlu rulosu ~4 cm ya da Ø40 PVC).
  Borunun ucu plakanın 2–3 mm üstünde.
- **Taban:** deliğin tam altında akrilik tartı + mama kabı (sığ, çelik önerildi).
  Tartı en son, boru konumuna göre sabitlenecek.
- **Arka panelin arkası:** Raspberry Pi + HX711.

## Servo ayarı (test edildi ✓)
- KAPALI = 90°
- AÇIK = 0° (plaka sola, montaj yönünde)
- `AngularServo(18, min_angle=0, max_angle=180, min_pulse_width=0.0005, max_pulse_width=0.0025, initial_angle=None)`
- Hareketten sonra `detach()` çağrılıyor, böylece servo titremiyor.

## HX711 durumu
- Pi ↔ HX711 haberleşmesi çalışıyor (lgpio ile bit-bang okuma). Boşta gürültü ~±20 birim.
- Load cell sinyali gelmiyordu: kırmızı kablonun (E+) lehimi kopuk çıktı, yeniden lehimlenmesi gerekiyor.
- Kablolar: kırmızı E+, siyah E−, beyaz A+, yeşil A− (beyaz/yeşil standarttan ters).
