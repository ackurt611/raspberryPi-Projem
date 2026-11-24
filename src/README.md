# Kodlar

Hepsi Pi'de `src/` klasöründe aynı dizinde durmalı (`main.py` ve `kalibrasyon.py`, `tarti.py`'yi içe aktarır).

| Dosya | Görev | Çalıştırma |
|---|---|---|
| `servo_test.py` | Servo aç/kapa testi | `python3 servo_test.py` |
| `hx711_test.py` | HX711 ham değer okuma (ilk haberleşme testi) | `python3 hx711_test.py` |
| `tarti.py` | HX711 okuma modülü; tek başına çalışınca canlı gram/ham değer gösterir | `python3 tarti.py` |
| `kalibrasyon.py` | Boş kap + bilinen ağırlıkla (1 kg paket) kalibrasyon → `kalibrasyon.json` | `python3 kalibrasyon.py` |
| `main.py` | Kaptaki mamayı hedef gramaja tamamlar, `besleme_gunlugu.csv`'ye yazar | `python3 main.py 40` |

## Sıra
1. Lehimden sonra `python3 tarti.py` → tartıya bastırınca ham değer belirgin değişmeli.
   Sürekli ±8388607 civarı görünüyorsa sinyal yok (lehim/kablo).
2. `python3 kalibrasyon.py` → mama kabı tartıda, içi boş; sonra 1 kg paket.
3. `python3 tarti.py` → artık gram gösterir; birkaç bilinen ağırlıkla kontrol et.
4. `python3 main.py 40` → besleme. Hedefi aşıyorsa `--pay`'i artır, eksik kalıyorsa azalt.

## main.py seçenekleri
| Seçenek | Varsayılan | Anlamı |
|---|---|---|
| `hedef` | 40 | Hedef gram |
| `--pay` | 3 | Hedefe kaç gram kala kapak kapansın (havadaki mama payı) |
| `--tolerans` | 5 | Kap hedefe bu kadar yakınsa kapak hiç açılmaz |
| `--max-sure` | 20 | Kapağın en uzun açık kalma süresi (sn) |
| `--akis-suresi` / `--akis-esigi` | 5 sn / 2 g | Bu sürede bu kadar artış yoksa "hazne boş/tıkalı" deyip kapatır |

Çıkış kodu: 0 = tamam/yeterli, 1 = kalibrasyon yok veya HX711 hatası, 2 = akış yok veya zaman aşımı.
Kapak her durumda (hata, Ctrl+C, kill) kapatılır.
