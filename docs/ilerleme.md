# İlerleme Günlüğü

Her çalışma oturumundan sonra en üste yeni bir kayıt eklenir.

## 2026-12-13
- Kalibrasyon denendi (`ayar.py`, 264 g cisim): Dara −2.532 (9 Aralık'ta ≈ −395.350), fark −2 → load cell'den sinyal yok, katsayı geçersiz (−0,01).
- Pi gücü normal (kırmızı LED sürekli yanıyor); HX711 tarafındaki 4 lehim fotoğrafta sağlam göründü.
- Kabloları kontrol ederken load cell'in kırmızı (E+) kablosu yine koptu (ikinci kez). Tamir yerine yeni load cell + HX711 kiti alınmasına karar verildi (tercihen 5 kg; bağlantı klemensle, kablolar karta sabitlenecek).
- `kalibrasyon.py`: fark çok küçük ya da eksi çıkarsa yanlış katsayı kaydetmeden uyarıp duruyor.
- Servo takıldı, hazne ağzı ayarlandı. `aci.py` ile doğrulandı: 90° ağzı kapatıyor, 0° açıyor (koddaki ayarlarla aynı).
- `src/besleme.py` eklendi: **saatli besleme** — belirli saatlerde (08:00, 20:00) kaba bakar, mama 20 g'ın altındaysa 50 g'a doldurur. Sürekli doldurma fikri bırakıldı (kedi sınırsız yer). Kap kaldırılma, hazne boş, zaman aşımı korumaları var; tartı bozuksa `MOD = "sure"`. Sahte donanımla simülasyonda denendi, Pi'de henüz değil.
- Sunum 16 Aralık → yeni kit yetişmeyebilir. Plan: kırmızı kabloyu yerel bir tamirciye/elektronikçiye lehimletmek, olmazsa süre moduyla sunmak.

## 2026-12-09
- Load cell kabloları HX711'e bağlandı, test kodu Pi'de Thonny ile `~/deneme.py` olarak çalıştırıldı (terminale uzun kod yapıştırma yarım kaldı; Thonny daha sağlam).
- **Tartı ağırlık okuyor ✓** Dara ≈ −395.350; yük konunca fark ≈ +74.000 (kararlı, ±50); yük kalkınca ~0'a dönüyor.
- İşaret doğru (`TERS = True` kalıyor). Boşta gürültü ±50, birkaç dakikada ~−300'lük yavaş kayma var (ısınma / sabitlenmemiş ayaklar) — her dökmeden önce dara alınarak çözülecek.
- HX711 lehimleri fotoğrafla kontrol edildi: köprü yok, sıra standart (kırmızı E+, siyah E−, beyaz A−, yeşil A+). Kablolar bantla sabitlenecek.
- `src/kalibrasyon.py` eklendi: hassas tartıda tartılmış bir cisimle katsayıyı bulur, Pi'de ~/tarti_katsayi.txt'ye yazar, canlı gram gösterir.
- Sırada: kalibrasyonu Pi'de çalıştırmak (Thonny'de `ayar.py` olarak), ikinci bir cisimle hassas tartıya karşı doğrulamak.

## 2026-11-30
- Load cell'in kırmızı (E+) kablosu yeniden lehimlendi.
- `src/tarti_test.py` eklendi: dara alır, tartıdaki ağırlık değişimini ve 1 kg ile ölçek katsayısını gösterir.
- Sırada: Pi'de tarti_test.py'yi çalıştırıp ağırlık okunduğunu doğrulamak.

## 2026-11-24
- Proje GitHub'a taşındı; notlar README ve docs/ altına aktarıldı.

## 2026-11-18 ve öncesi (claude.ai proje sohbetlerinden)
- Servo (EMAX ES08MA II) test edildi: KAPALI = 90°, AÇIK = 0°. `detach()` ile titreme giderildi.
- gpiozero + lgpio sudo gerekmeden kuruldu.
- HX711 ile Pi arasında haberleşme çalışıyor (lgpio bit-bang, `hx711_test.py`); boşta gürültü ~±20 birim.
- Load cell'den sinyal gelmemesinin sebebi bulundu: kırmızı (E+) kablonun lehimi kopuk.
- Akrilik tartı monte edildi; perçin ayaklar henüz sabitlenmedi.
- Mekanik yerleşim kararlaştırıldı (hazne, boru, kapak plakası, tartı konumu) — bkz. proje-notlari.md.

## Sıradaki adımlar
1. Yeni load cell + HX711 kitini bağla (klemens, kabloları sabitle), `tarti_test.py` ile doğrula, hassas tartıyla kalibrasyon (`kalibrasyon.py`).
2. Servoyu rafın altına sabitle, kapak plakasını takıp aç/kapa dene.
3. Hazne + boruyu yerleştir, mama akışını test et.
