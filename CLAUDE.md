# Claude Code için proje bağlamı

Otomatik kedi mama kabı — Raspberry Pi 3B+ dönem ödevi. Genel bilgi README.md'de, ayrıntılı notlar docs/proje-notlari.md'de.

## Çalışma kuralları
- Her oturum sonunda docs/ilerleme.md'nin en üstüne tarihli kısa bir kayıt ekle ve README'deki durum listesini güncelle.
- Kod src/ altında tutulur; Pi'de çalışacak, Python 3 + gpiozero + lgpio kullanır.
- Commit mesajları Türkçe ve kısa olsun (ör. "HX711 kalibrasyon kodu eklendi").

## Pi'nin kısıtları (kod yazarken dikkate al)
- Kullanıcı: yusuf, host: yusuf011173.local. Şifre bilinmiyor → sudo yok; sudo gerektiren çözüm önerme.
- Erişim connect.raspberrypi.com (Screen sharing / Remote shell) üzerinden.
- Pi'nin klavye düzeni Türkçe klavyeyle uyuşmuyor; kodu kopyala-yapıştırla (Ctrl+Shift+V) aktarılabilecek şekilde ver.

## Donanım sabitleri
- Servo: GPIO18, AngularServo(min_angle=0, max_angle=180, min_pulse_width=0.0005, max_pulse_width=0.0025, initial_angle=None). Varsayılan KAPALI=90°, AÇIK=0°; gerçek açılar src/servo_ayar.json'da (servo_ayar.py ile ayarlanır), kod src/kapak.py'de. Hareketten sonra detach().
- HX711: DT=GPIO5, SCK=GPIO6, lgpio ile bit-bang okuma. Load cell A+/A− ters bağlı → okunan değerin işareti çevrilmeli.
