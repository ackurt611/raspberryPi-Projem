# Deftere yazılacak sunum notu (16 Aralık, 7 dk)

Tam metin `sunum-akisi.md`'de. Bu, deftere elle yazılacak kısa hali.

```
SUNUM - OTOMATIK KEDI MAMA KABI (7 dk)

ONCESI (10 dk once)
- Kamera: hazne, boru agzi, kap, HX711, Pi gorunuyor
- Hazne: az mama | Kap: BOS, tartinin yaninda
- Terminal: pkill -f besleme.py; pkill -f aci.py
- Komut yazili, ENTER YOK:
  cd ~/Downloads/deneme && python3 besleme.py
- Video acik, basta durdurulmus
- Ekran paylas -> BILGISAYAR SESI denendi
- Telefon sessiz

1) GIRIS (30 sn) - YUZ
- Herkese merhaba, hocam merhaba
- RPi tabanli otomatik kedi mama kabi
- Kedi yalnizken gunde 3 kez tartar, azsa kendisi doldurur
- "Once parcalari canli gostereyim" -> KAMERAYI CEVIR

2) PARCALAR (1 dk) - CIHAZ (yukaridan asagi, mamanin yolu)
  Goster -> 3-4 sn tut -> konus
- Hazne -> boru: mama burada, borudan iner
- Servo + kapak: kapagi acar/kapar = MUSLUK
- Kap + tarti: icinde LOAD CELL = agirlik sensoru, kucuk sinyal
- HX711 (yaklastir): sinyali GUCLENDIRIR, SAYIYA cevirir -> gram
- Raspberry Pi 3B+: kucuk bilgisayar, Python kodum burada,
  tartiyi okur, servoya ne zaman acilacagini soyler, PINLERE bagli
  (Pi = beyin, load cell = tarti, HX711 = cevirmen, servo = musluk)

3) KURAL + CANLI (1 dk 15 sn) - KAP
- 08:00 / 17:00 / 24:00 tartar
- 15 g'dan az -> kapak acilir -> 20 g'a yaklasinca kapanir
- Kap yok / hazne bos -> dokmez, uyari verir
- "Simdi programi baslatiyorum"
  1. ENTER
  2. Bos kap tartiya -> goster -> ENTER  ("dara = bos kabi sifirlar")
  3. MASAYA DOKUNMA -> kapak acilir ("tarti surekli olcuyor")
  4. Kapanir ("hedefe yaklasinca yavasca kapatti")
  5. Grami oku, kabi goster ("hedef 20 g")
  6. CTRL+C ("sonraki saati bekliyordu, durduruyorum")
- Fazla cikarsa: "borudaki mama kapanirken dusuyor"
- B PLANI: Ctrl+C -> "aksilik oldu, videoda gosterecegim" -> videoya gec

4) VIDEO (max 3 dk) - EKRAN PAYLAS + SES
- "Canlida ben baslatinca doldurdu. Asil gorev:
   kedi yedikten sonra KENDISI doldurmasi.
   Canlida bekleyemeyecegim icin video cektim.
   Kontrol saatini cekim icin birkac dk sonraya ayarladim,
   normalde 8, 17, 24."
- Tam ekran -> SUS
- Bitince PAYLASIMI DURDUR

5) ZORLUKLAR (45 sn) - YUZ
- 1: Load cell kablosu koptu -> yeni load cell + sicak silikon
- 2: Ilk denemede 20 g yerine 33 g dokuldu
     -> surekli olcup erken kapatma
     -> yari acma + yavas kapama = az sacilma
- (Sure kalirsa: huni tikandi -> agzini genislettim)

6) KAPANIS (30 sn) - YUZ
- Ileride: Pi acilinca otomatik baslama, hazne seviye sensoru, egimli oluk
- "Dinlediginiz icin tesekkurler, sorulariniz varsa cevaplayabilirim"

SURE: 0:30 giris | 1:30 parcalar | 2:45 canli | 5:45 video | 6:30 zorluk | 7:00 son

SORU GELIRSE
- Kalibrasyon: 264 g'lik cisimle sayinin kac grama denk geldigini hesapladim
- Dara: bos kabin agirligini sifir kabul etmek
- Gunde max: ~60 g (3 kontrol x 20 g'a tamamlama); kedi yemediyse eklemez; koddan degistirilebilir
- GPIO: Pi'deki baglanti igneleri, servo ve HX711 bagli
- Servo: Pi sinyal gonderir, sinyal uzunlugu = aci; 90 kapali, 60 acik
- Neden Pi: icinde saat var, Python, her beslemeyi dosyaya kaydeder
- Elle mi baslatiyorsun: su an evet, otomatik baslama sonraki adim, kodu hazir
- Bilmiyorsam: "Tam bilmiyorum hocam, arastirip ogrenecegim"
```
