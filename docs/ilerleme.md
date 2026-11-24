# İlerleme Günlüğü

Her çalışma oturumundan sonra en üste yeni bir kayıt eklenir.

## 2026-11-24 (4. oturum)
- Hazne (şeffaf kap + mavi huni) yapıştırılarak sabitlendi.
- `src/kapak.py` eklendi: servo kontrolü ayrı modüle alındı; açılar `servo_ayar.json`'dan okunuyor.
- `src/servo_ayar.py` eklendi: kapak açılarını Pi'de kod düzenlemeden ayarlama (sayı/k/a/t/d/s/q komutları) ve süreli aç-kapa ile mama akış testi.
- `main.py` artık `kapak.py`'yi kullanıyor. Simülasyonda test edildi; donanımda henüz denenmedi.
- Sıradaki: plakayı yapıp servo koluna yapıştırmak, `servo_ayar.py` ile açıları ayarlamak, sızıntı/akış testi. Lehim ertelendi.

## 2026-11-24 (3. oturum)
- Hazne seçildi: şeffaf ölçü kabı (~500 ml) + mavi protein hunisi; huninin ucu raftaki delikten aşağı iniyor.
- Huni ucuna beyaz bir boru parçası geçirilerek ağız kapak plakasına yaklaştırıldı.
- Servo rafın altına (beyaz takozla) monte edildi; karton kapak plakası denendi → çok dar ve esnek, plastik plakayla değiştirilecek.
- Sıradaki: hazneyi sabitlemek (vida yok → montaj bandı/sıcak silikon, kap arka panele cırt bantla), kolu plastikle güçlendirip kablo bağı + yapıştırıcıyla servo koluna bağlamak.

## 2026-11-24 (2. oturum)
- `src/tarti.py` eklendi: HX711 okuma modülü (zaman aşımı, uç değer eleme, işaret düzeltme, kalibrasyon dosyası).
- `src/kalibrasyon.py` eklendi: boş kap + 1 kg paketle ölçek katsayısı, `kalibrasyon.json`'a kayıt.
- `src/main.py` eklendi: hedef gramaja kadar besleme; havadaki mama payı, tolerans, zaman aşımı ve "hazne boş" algılama; CSV günlüğü.
- Kodlar Pi'de değil, sahte GPIO ile simülasyonda denendi; gerçek donanımda henüz test edilmedi.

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
1. Kırmızı E+ kablosunu yeniden lehimle, `tarti.py` ile ağırlık değişimini doğrula.
2. Yeni kodları Pi'ye aktar (`tarti.py`, `kalibrasyon.py`, `main.py` aynı klasörde), `kalibrasyon.py` çalıştır.
3. Servoyu rafın altına sabitle, kapak plakasını takıp aç/kapa dene.
4. Hazne + boruyu yerleştir, `main.py` ile mama akışını test et, `--pay` değerini ayarla.
5. (İsteğe bağlı) Belirli saatlerde otomatik besleme: `crontab -e` (sudo gerektirmez).
