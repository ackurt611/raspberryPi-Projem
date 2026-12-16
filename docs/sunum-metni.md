# Sunum metni (provada birlikte düzenlenen hali)

Parantez içindekiler yapılacak hareketler, söylenmez.

**1. Giriş (kamera yüzde)**
Herkese merhaba, ben Yusuf Bahadır. Sizlere dönem projemi anlatacağım. Projem Raspberry Pi tabanlı otomatik kedi mama kabı. Sistemim günde 3 kez mama kabının ağırlığını kontrol ediyor; 15 gramın altındaysa yaklaşık 20 grama tamamlıyor. Şimdi parçaları canlı göstereyim. *(kamerayı cihaza çevir)*

**2. Parçalar (kamera cihazda)**
*(hazneyi göster)* Mama bu haznede duruyor. Hemen altında bir huni var, mama bu huniden akıyor. *(servoyu göster)* Huninin ağzını açıp kapatan bir servo motor ve ona bağlı bir kapak var. *(kabı ve altını göster)* Burada mama kabım var; hemen altında load cell var, yani ağırlık sensörü. *(HX711'i göster, kamerayı yaklaştır)* Load cell'in verdiği sinyal çok zayıf olduğu için bir HX711 kartı kullandım. Bu kart sinyali güçlendirip Pi'nin anlayacağı sayıya çeviriyor; böylece mamayı gram olarak ölçebiliyorum. *(Pi'yi göster)* En son da Raspberry Pi 3B+ var. Yazdığım Python kodu burada çalışıyor; tartıyı okuyor ve servoya ne zaman açılacağını söylüyor.

**3. Kural + canlı (kamera kapta)**
Sistem mama kabını sabah 8, akşam 5 ve gece 12'de kontrol ediyor. Olması gerekenden az mama varsa ekleme yapıyor. Kap yoksa ya da hazne boşsa mama dökmüyor ve uyarı veriyor. Şimdi programı başlatıyorum. *(Enter, boş kabı tartıya koy, Enter)* Önce boş kabı tartıp sıfırlıyor, buna dara deniyor. *(masaya dokunma, kapak açılır)* Kap boş olduğu için kapağı açtı, tartı sürekli ölçüyor. *(kapak kapanır)* Hedefe yaklaşınca kapağı kapattı. *(gramı oku, kabı göster)* Kapta … gram var. *(Ctrl+C)* Programı durduruyorum.

**4. Video (Chrome sekmesini paylaş, "Sekme sesini de paylaş" tikli)**
Canlıda programı ben başlatınca kabı doldurdu. Asıl görevi ise kedi mamayı yedikten sonra kabı kendiliğinden doldurması. Bunu canlıda bekleyemeyeceğim için video çektim. Çekimde beklememek için kontrol saatini birkaç dakika sonrasına ayarlamıştım; normalde sabah 8, akşam 5 ve gece 12'de çalışıyor. *(videoyu oynat, sus; bitince paylaşımı durdur)*

**5. Zorluklar (kamera yüzde)**
Projede iki önemli sorunla karşılaştım. Birincisi, load cell'in kabloları çok inceydi ve koptu; load cell'i değiştirip lehimleri sıcak silikonla sağlamlaştırdım. İkincisi, ilk denemede mama çok hızlı aktı ve 20 gram yerine 33 gram döktü. Kodu, tartı sürekli ölçüp hedefe yaklaşınca kapağı kapatacak şekilde değiştirdim. Kapağı da yarıya kadar açıp yavaş kapatarak mamanın etrafa saçılmasını azalttım.

**6. Kapanış (kamera yüzde)**
İleride Pi açılınca programın kendiliğinden başlamasını, hazneye mama seviyesini ölçen bir sensör ve mamanın saçılmadan inmesi için eğimli bir oluk eklemeyi düşünüyorum. Dinlediğiniz için teşekkür ederim, sorularınız varsa cevaplayabilirim.

**Gram fazla çıkarsa:** Kapak kapanırken huninin içindeki mama da düştüğü için birkaç gram fazla olabiliyor.

**B planı (canlıda sorun çıkarsa):** Ctrl+C → "Canlıda bir aksilik oldu, ama sistemin çalıştığını şimdi videoda göstereceğim." → videoya geç.
