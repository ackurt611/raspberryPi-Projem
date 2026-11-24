# İlerleme Günlüğü

Her çalışma oturumundan sonra en üste yeni bir kayıt eklenir.

## 2026-11-24
- Proje GitHub'a taşındı; notlar README ve docs/ altına aktarıldı.
- Plan değişti: E+ lehimi sonraya bırakıldı, önce servo montajı yapılacak (yüzey zımparalanıp çift taraflı montaj bandıyla).
- Montaj sonrası plaka hizası için `src/servo_ayar.py` eklendi (açı gir → servo gider).
- Mevcut plaka: tek kat oluklu karton şerit, kola takılı (foto: `fotograflar/2026-11-24-servo-karton-plaka.jpg`). Uzun ve dar, kola yakın yerde kırılma izi var. Plan: ~10 cm plastik cetvel kol + ucunda ~6×6 cm kapak parçası.
- Hazne: şeffaf gövdeli, mavi tabanlı plastik mama kabı yapıştırıldı, huniye geçiriliyor. Şeffaf kısmın altı kapalı, delinmesi gerekiyor (~3,5–4 cm, ısıtılmış metalle başlatıp genişletme önerildi).

## 2026-11-18 ve öncesi (claude.ai proje sohbetlerinden)
- Servo (EMAX ES08MA II) test edildi: KAPALI = 90°, AÇIK = 0°. `detach()` ile titreme giderildi.
- gpiozero + lgpio sudo gerekmeden kuruldu.
- HX711 ile Pi arasında haberleşme çalışıyor (lgpio bit-bang, `hx711_test.py`); boşta gürültü ~±20 birim.
- Load cell'den sinyal gelmemesinin sebebi bulundu: kırmızı (E+) kablonun lehimi kopuk.
- Akrilik tartı monte edildi; perçin ayaklar henüz sabitlenmedi.
- Mekanik yerleşim kararlaştırıldı (hazne, boru, kapak plakası, tartı konumu) — bkz. proje-notlari.md.

## Sıradaki adımlar
1. Servoyu rafın altına sabitle, kapak plakasını takıp `servo_ayar.py` ile hizala, aç/kapa dene.
2. Plaka yüksekliğine göre boru boyunu belirle; hazne + boruyu yerleştir, mama akışını test et.
3. Kırmızı E+ kablosunu yeniden lehimle, `hx711_test.py` ile ağırlık değişimini doğrula.
