# Canlı Sunum Akışı — 16 Aralık (7 dakika)

Hocanın kuralları: kamera ve mikrofon açık, en fazla 7 dakika, ürünler kamerada canlı gösterilecek, çalışma videosu ekran paylaşımıyla oynatılacak.

## Ders öncesi hazırlık (sıra gelmeden ~10 dk önce)
- [ ] Cihaz masada, bilgisayar kamerasının tam karşısında; Pi, HX711, servo ve kap kadrajda görünüyor.
- [ ] Hazneye az mama kondu, mama kabı boş ve tartının yanında.
- [ ] Pi açık, saati doğru; connect.raspberrypi.com'da terminal açık.
- [ ] Açık kalmış program yok: `pkill -f besleme.py; pkill -f aci.py`
- [ ] Demo saati silindi: `sed -i 's/^BESLEME_SAATLERI = .*/BESLEME_SAATLERI = ["08:00", "17:00", "00:00"]/' ~/Downloads/deneme/besleme.py`
- [ ] Terminalde `cd ~/Downloads/deneme && python3 besleme.py` yazılı, **Enter'a basılmadı**.
- [ ] Kısaltılmış video (donanım tanıtımı ve başlatma kesilmiş, en fazla 3 dk) bir oynatıcıda açık, başta duraklatılmış.
- [ ] Ekran paylaşımında "bilgisayar sesini paylaş" seçeneği denendi.
- [ ] Bu not ekranın yanında ya da kâğıtta.

## Akış

| Süre | Bölüm | Ekranda ne var | Ne yapıyorsun |
|---|---|---|---|
| 0:00–0:30 | 1. Giriş | Kamera, yüzün | Kendini ve projeyi tanıt |
| 0:30–1:30 | 2. Parçalar | Kamera, cihaz | Parçaları sırayla göster |
| 1:30–2:45 | 3. Nasıl çalışıyor + canlı | Kamera, cihaz | Enter'a bas, bir doldurma göster |
| 2:45–5:45 | 4. Video | Ekran paylaşımı | Kedi yiyor → saat gelince kap kendiliğinden doluyor |
| 5:45–6:30 | 5. Zorluklar | Kamera, yüzün | Paylaşımı durdur, iki sorunu anlat |
| 6:30–7:00 | 6. Kapanış | Kamera, yüzün | Gelecek planı, teşekkür |

Canlı gösterim videodan **önce** çünkü canlıda bir aksilik olursa video sistemin çalıştığını zaten kanıtlıyor.

**İş bölümü:** canlıda parçalar, programın başlatılması ve bir doldurma; videoda sadece canlıda gösterilemeyen kısım: kedinin mamayı yemesi ve kontrol saati gelince kabın kendiliğinden dolması. Böylece aynı şey iki kez gösterilmiyor.

### Videoyu kısaltma (CapCut)
- **Kes:** baştaki donanım tanıtımı (canlıda yapılıyor) ve terminale komut yazıp başlattığın kısım (canlıda yapılıyor).
- **Kes:** kontrol saatini beklediğin boş anlar.
- **Bırak:** kedinin mamayı yemesi → kontrol saati gelince kapağın açılması ve kabın dolması → kapanınca ekrandaki gram.
- Hedef: en fazla 3 dakika (2,5 dk daha rahat).

### 1. Giriş (30 sn), kamera yüzünde
> Merhaba hocam. Projem Raspberry Pi ile otomatik kedi mama kabı. Kedi evde yalnızken sistem günde üç kez kaptaki mamayı tartıyor; mama azaldıysa kabı kendisi dolduruyor. Önce parçaları canlı göstereyim.

Kamerayı cihaza çevir. Önce 2–3 sn cihazın tamamı görünsün.

### 2. Parçalar (1 dk), mamanın yolu boyunca yukarıdan aşağı
Her parçayı parmağınla göster, 3–4 sn kamerada tut, sonra konuş. HX711 küçük: kamerayı ona yaklaştır.

| Göster | Söyle |
|---|---|
| Hazne + boru | Mama üstteki bu haznede duruyor, borudan aşağı iniyor. |
| Servo + kapak | Bu servo motor. Borunun ağzındaki kapağı açıp kapatıyor; mamanın musluğu gibi. |
| Kap + altındaki tartı | Kap bu tartının üstünde duruyor. Tartının içinde load cell var, yani ağırlık sensörü. Üstüne ağırlık binince çok küçük bir sinyal üretiyor. |
| HX711 (küçük kart) | Bu HX711. Load cell'in sinyali çok zayıf; HX711 onu güçlendirip Pi'nin anlayacağı sayıya çeviriyor. Böylece mamayı gram olarak ölçebiliyorum. |
| Raspberry Pi + kablolar | Bu da Raspberry Pi 3B+, küçük bir bilgisayar. Yazdığım Python kodu burada çalışıyor; tartıyı okuyor, servoya ne zaman açılacağını söylüyor. Servo ve HX711 bu pinlere bağlı. |

### 3. Nasıl çalışıyor + canlı çalıştırma (1 dk 15 sn), kamera kapta ve borunun ağzında
> Sistem sabah 8, akşam 5 ve gece 12'de kabı tartıyor. Kapta 15 gramdan az mama varsa kapağı açıyor, 20 grama yaklaşınca kapatıyor. Kap kaldırılırsa ya da hazne boşsa mama dökmüyor, uyarı veriyor. Şimdi programı başlatıyorum.

| Yap | Söyle |
|---|---|
| Terminalde **Enter** | (Program boş kabı istiyor.) |
| Boş kabı tartının ortasına koy, kabı göster, **Enter** | Önce boş kabı tartıp sıfırlıyor, buna dara deniyor. |
| **Masaya dokunma**, kapak açılır | Kap boş olduğu için kapağı açtı. Tartı saniyede birkaç kez ölçüyor. |
| Kapak kapanır | Hedefe yaklaşınca kapağı yavaşça kapattı. |
| Ekrandaki gramı oku, dolu kabı kameraya göster | Kapta … gram var. Hedef 20 gramdı. |
| **Ctrl+C** | Program şimdi bir sonraki kontrol saatini bekliyordu, durduruyorum. |

Dara alınırken ve mama akarken masaya dokunma, yaslanma: tartı bunu da ölçer.

**B planı:** mama akmazsa, servo takılırsa ya da hata çıkarsa uğraşma. Ctrl+C'ye bas ve
> Canlıda bir aksilik oldu, ama sistemin çalıştığını şimdi videoda göstereceğim.

de, videoya geç.

### 4. Video (en fazla 3 dk), ekran paylaşımı
> Canlıda kabı ben başlatınca doldurdu. Asıl görev ise kedi yedikten sonra kabı kendiliğinden doldurması. Bunu canlıda bekleyemeyeceğim için video çektim. Çekimde beklememek için kontrol saatini birkaç dakika sonrasına ayarlamıştım; normalde sabah 8, akşam 5 ve gece 12.

Ekranı **bilgisayar sesiyle** paylaş, videoyu tam ekran oynat, bitene kadar konuşma. Bitince **paylaşımı durdur**.

### 5. Zorluklar (45 sn), kamera yüzünde
> Projede iki önemli sorunla karşılaştım. Load cell'in kabloları çok inceydi ve koptu; load cell'i değiştirip lehimleri sıcak silikonla sağlamlaştırdım. İlk denemede mama çok hızlı aktı ve 20 gram yerine 33 gram döktü; kodu, tartı sürekli ölçüp hedefe yaklaşınca kapatacak şekilde değiştirdim. Kapağı da yarıya kadar açıp yavaş kapatarak mamanın etrafa saçılmasını azalttım.

Süre kalırsa: huninin ağzı dar olduğu için mamanın tıkandığını, ağzını kesip genişlettiğini ekle.

### 6. Kapanış (30 sn), kamera yüzünde
> İleride Pi açılınca programın kendiliğinden başlamasını, hazneye mama seviyesini ölçen bir sensör ve mamanın saçılmadan inmesi için eğimli bir oluk eklemeyi düşünüyorum. Dinlediğiniz için teşekkür ederim, sorularınız varsa cevaplayabilirim.

## Soru gelirse
| Soru | Kısa cevap |
|---|---|
| Kalibrasyon nedir? | Tartıyı ayarlamak: ağırlığını bildiğim 264 gramlık bir cisimle okunan sayının kaç grama denk geldiğini hesapladım. |
| Günde en fazla ne kadar döker? | Yaklaşık 60 gram: günde 3 kontrol var, her birinde kabı en fazla 20 grama tamamlıyor. Kedi yemediyse hiç eklemiyor. Miktar koddan değiştirilebilir. |
| Dara nedir? | Boş kabın ağırlığını sıfır kabul etmek; program başlarken boş kabı tartıp sıfırlıyor. |
| GPIO pinleri? | Pi'nin üstündeki bağlantı iğneleri; servo ve HX711 bunlara bağlı. |
| Servo nasıl dönüyor? | Pi sinyal gönderiyor, sinyalin uzunluğu açıyı belirliyor: 90° kapalı, 60° açık. |
| Neden Raspberry Pi? | İçinde saat var, saatli kontrol kolay; Python ile yazdım ve her beslemeyi bir dosyaya kaydediyor. |

Bilmediğin bir şey sorulursa: "Onu tam bilmiyorum hocam, araştırıp öğreneceğim."
