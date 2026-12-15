# İlerleme Günlüğü

Her çalışma oturumundan sonra en üste yeni bir kayıt eklenir.

## 2026-12-15
- **Otomatik başlatma:** `besleme.py --oto` Enter beklemeden son elle alınan darayı (`~/tarti_dara.txt`) kullanıyor; elle çalıştırınca dara bu dosyaya kaydediliyor. Pi açılınca kullanıcı crontab'ındaki `@reboot` satırı (60 sn bekleyip saat eşitlensin diye) programı başlatıyor, çıktı `~/besleme_cikti.log`'da (sudo gerekmiyor). `pkill` ile durdurulunca da kapak kapanıyor (SIGTERM). Sunumdan önce risk almamak için Pi'ye **kurulmadı**; sunumda "ileride" olarak anlatılacak.
- Demo videosu çekildi (boş kap → saatli kontrol → otomatik doldurma), iki parça CapCut'ta birleştirildi. Sunumdan önce en fazla 3 dakikaya kısaltılacak.
- Canlı sunum akışı hazırlandı (`docs/sunum-akisi.md`): giriş, parçalar, canlı tek doldurma (`BASLARKEN_KONTROL`), video, zorluklar, kapanış; B planı ve soru-cevap notları dahil.
- Yeni 5 kg load cell eski HX711'e lehimlendi (kırmızı E+, siyah E−, beyaz A+, yeşil A−).
- `deneme.py`: dara −416.398, boşta fark ±60 (~±0,15 g), 264 g ile fark ≈ 110.600–110.700 (kararlı), kaldırınca ~0'a dönüyor. Yön doğru, `TERS = True` aynen kalıyor.
- **Kalibrasyon:** KATSAYI = 418,46 (`~/tarti_katsayi.txt`). Canlı ölçüm 263,8–264,2 g, boşta 0,0–0,3 g.
- `besleme.py` Pi'ye kopyalandı (`~/Downloads/deneme/besleme.py`), ilk otomatik besleme yapıldı: hedef 20 g, sonuç **33,6 g**. Akış çok hızlı (~0,3 sn'de ~15 g) ve kapak açılırken 0,6 sn tartıya bakılmıyordu → hedefi aştı.
- Doldurma **darbeli** yapıldı: kapak `DOZ_SN` (0,2 sn) açılıp kapanıyor, mama oturunca tartılıyor, hedefe kadar tekrar. Hazne boş: art arda 3 dozda artış yoksa. Güvenlik: en fazla 25 doz. Simülasyonda 20–60 g/sn akışlarda sonuç 20,0–22,5 g; hazne boş ve kap kaldırılma senaryoları da doğru durdu.
- Mekanik destek eklendi, hazneye 100–150 g mama konuldu. Darbeli doldurma Pi'de: 12 dozda **19,0 g** (hedef 20 g). Dozlar düzensiz (0–5 g), arada artmayan dozlar var → `BOS_DOZ` 3'ten 5'e çıkarıldı (yanlış "hazne boş" uyarısı olmasın).
- Mama etrafa saçılıyor. Kapak artık 0,4 sn'de adım adım kapanıyor (`YAVAS_KAPANMA_SN`); mekanik öneri: kabın arka yarısına karton yaka, kapak altına pet şişe huni, alta tepsi.
- Yavaş kapanmayla tek dozda 26,3 g düştü ama saçılma azaldı. `DOZ_SN` 0,05 / `YAVAS_KAPANMA_SN` 0,3 ile 4 dozda 26,8 g ve saçılma arttı → her açılıp kapanma mamayı savuruyor.
- **Tek seferde doldurma** (`DOLDURMA = "tek"`, varsayılan): kapak bir kez açılır, tartı ~0,1 sn'de bir okunur, hedefe `KAPAT_PAYI` (10 g) kala yavaşça kapanır. Eksik kalırsa en fazla 2 kısa doz. Ekranda "sonradan düşen" miktar yazıyor, `KAPAT_PAYI` buna göre ayarlanacak. Darbeli mod `DOLDURMA = "darbeli"` ile hâlâ seçilebilir.
- Pi'de tek seferde doldurma: kapak açılır açılmaz ilk okumada 24 g → sonuç 25,3 g. Sebep: borunun içinde ve kapağın üstünde biriken mama açılınca hep birden düşüyor (kapanma gecikmesi sadece 1,3 g). Kapandıktan 1 dk sonra 28,4 g → kapalıyken sızıntı şüphesi (mama taneleri kapak-boru aralığından küçük olabilir; iri mama ya da boru ağzına köpük bant önerildi).
- `aci.py` ile açı denemesi: **60°'de mama düzgün akıyor** → `ACIK = 60` (yarı açık, daha yavaş akış, az saçılma). Başlangıçta servo titriyor: kapak desteğe dayanıyor olabilir, `KAPALI` 85 denenecek.

## 2026-12-14
- Kırmızı E+ kablosu yeniden lehimlendi. Kodlar Pi'de `~/Downloads/deneme/` klasöründe (`deneme.py`, `ayar.py`, `aci.py`).
- `deneme.py` testi: dara −395.704 (9 Aralık ile aynı), boşta fark ±100, 264 g ile fark ≈ 104.400 (±100, kararlı), kaldırınca ~−200'e dönüyor (~0,5 g).
- **Kalibrasyon tamam:** boş kap (~320 g) tartıdayken 264 g ile KATSAYI = 395,70 (`~/tarti_katsayi.txt`). Canlı ölçüm 264,0–264,2 g.
- Huni sıkışması: protein hunisinin dişli boynu (~2 cm) mamayı tıkıyordu → huni sökülüp ağzı ~4,5–5 cm olacak şekilde kesildi. Raf deliğinden kapağa kadar boru (zımpara halkası, düz yüzü içte) ve ağzı kapatacak ~7×7 cm plaka yapılacak.
- `besleme.py`: kontrol saatleri 08:00, 17:00, 00:00; kapta 15 g'dan az varsa 20 g'a tamamlanır (günde en fazla ~60 g).
- Kap kediler için öne kaydırıldı (mama kabın arka kısmına düşüyor), kutu + tartı yükseltildi.
- Kutu kaydırılırken load cell yine sinyal vermez oldu: `deneme.py` ham ≈ −2.520 sabit (13 Aralık'taki arızanın aynısı). Kırmızı E+ tamirciye tekrar lehimletildi, sonuç değişmedi; bu sırada beyaz kablo da koptu. Yanlış katsayı (0,04) `~/tarti_katsayi.txt`'ye yazıldı, yeni kalibrasyonla düzelecek.
- Pi pini voltaj dedektörü olarak kullanıldı (GPIO17 pull-down, SCK low tutularak): HX711 E+ yuvasında voltaj VAR → **kart sağlam, arıza eski load cell'in kablosunda.**
- Yeni 5 kg load cell + HX711 seti alındı. Yeni load cell akrilikler arasına doğru yönde (ok aşağı) takılı → `TERS` yeniden kontrol edilecek. Pinleri lehimli, sağlam olduğu bilinen **eski HX711** kullanılacak; yenisi yedek. Lehim: kırmızı E+, siyah E−, beyaz A+, yeşil A− (karttaki yazılara göre) + sıcak silikon.
- Thonny bir ara görünmez kaldı ("Delegated to an existing Thonny instance"); çözüm `pkill -f thonny` ya da kodları terminalden `python3 ~/Downloads/deneme/...` ile çalıştırmak.

## 2026-12-13
- Kalibrasyon denendi (`ayar.py`, 264 g cisim): Dara −2.532 (9 Aralık'ta ≈ −395.350), fark −2 → load cell'den sinyal yok, katsayı geçersiz (−0,01).
- Pi gücü normal (kırmızı LED sürekli yanıyor); HX711 tarafındaki 4 lehim fotoğrafta sağlam göründü.
- Kabloları kontrol ederken load cell'in kırmızı (E+) kablosu yine koptu (ikinci kez). Yeni load cell + HX711 kiti araştırıldı (tercihen 5 kg); sunum yakın olduğu için önce kablo yeniden lehimlenecek, kit yedek.
- `kalibrasyon.py`: fark çok küçük ya da eksi çıkarsa yanlış katsayı kaydetmeden uyarıp duruyor.
- Servo takıldı, hazne ağzı ayarlandı. `aci.py` ile doğrulandı: 90° ağzı kapatıyor, 0° açıyor (koddaki ayarlarla aynı).
- `src/besleme.py` eklendi: **saatli besleme** — belirli saatlerde (08:00, 20:00) kaba bakar, mama 20 g'ın altındaysa 50 g'a doldurur. Sürekli doldurma fikri bırakıldı (kedi sınırsız yer). Kap kaldırılma, hazne boş, zaman aşımı korumaları var; tartı bozuksa `MOD = "sure"`. Sahte donanımla simülasyonda denendi, Pi'de henüz değil.
- Tartı montajı fotoğrafla kontrol edildi: load cell iki akriliğe doğru bağlı (bir uç alt, bir uç üst); etiketteki ok yukarı bakıyor → hücre ters takılı, `TERS = True` bunun sonucu, söküp çevrilmeyecek. Perçin ayakların uçları üst akriliğe değmemeli.
- Sunum 16 Aralık → yeni kit yetişmeyebilir. Plan: kırmızı kabloyu 14 Aralık'ta lehimlemek (gerekirse tamirciye), olmazsa süre moduyla sunmak.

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
1. ~~Yeni load cell + kalibrasyon~~ ✓ ~~Kablo sabitleme~~ ✓
2. `ACIK = 60` ile 3 deneme (son gram, sızıntı, saçılma); gerekirse `KAPALI = 85`, `KAPAT_PAYI` ayarı.
2b. Hocanın sunum istekleri.
3. Gerçek mamayla `aci.py` testi: sızıntı, kapak sarkması, akış, sıkışma.
4. `besleme.py`'yi Pi'ye aktar, ilk tam deneme, `PAY` ayarı, 3–4 deneme sonucu tablo.
5. (15 Aralık) Video, Pi'yi telefon hotspot'una bağlama, sunum hazırlığı.
