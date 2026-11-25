# İlerleme Günlüğü

Her çalışma oturumundan sonra en üste yeni bir kayıt eklenir.

## 2026-11-25
- Servo kolu ölçüldü: 13 cm, fazla uzun. Mil merkezi → plaka merkezi 5 cm'ye kısaltılmasına karar verildi (önceki 7–8 cm hedefi de güncellendi).
- Servo, mil merkezi deliğin merkezinden 5 cm uzakta olacak şekilde deliğe yaklaştırılacak.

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
1. Kırmızı E+ kablosunu yeniden lehimle, `hx711_test.py` ile ağırlık değişimini doğrula.
2. Kolu 5 cm'ye kısalt, servoyu deliğin merkezinden 5 cm uzağa bantla geçici sabitle, `servo_test.py` ile aç/kapa dene; sorun yoksa kalıcı yapıştır.
3. Hazne + boruyu yerleştir, mama akışını test et.
