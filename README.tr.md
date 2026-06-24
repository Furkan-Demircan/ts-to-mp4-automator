# tsToMp4

[![English](https://img.shields.io/badge/Language-English-blue.svg)](README.md)

`.ts` uzantılı video dosyalarınızı yeniden kodlama (re-encode) yapmadan, kalite kaybı yaşamadan ve çok hızlı bir şekilde `.mp4` formatına dönüştürmenizi sağlayan, Tkinter arayüzlü basit bir Python betiği.

Artık FFmpeg'i sisteminize manuel olarak kurmanıza gerek yok! Proje içerisindeki `Binaries` klasöründe yer alan `ffmpeg.exe` dosyası sayesinde uygulama otomatik olarak çalışır.

## Özellikler
- **Toplu İşlem**: Aynı anda birden fazla `.ts` dosyasını seçip dönüştürebilirsiniz.
- **Çok Hızlı Dönüştürme**: `-c copy` parametresi kullanılarak videolar yeniden kodlanmaz (re-encode edilmez), bu sayede işlem saniyeler sürer ve kalite korunur.
- **Gömülü FFmpeg**: Sistemde FFmpeg kurulu olup olmamasına bakılmaksızın `Binaries` klasöründeki uygulama üzerinden çalışır.
- **Kullanıcı Dostu**: Basit bir dosya seçme penceresi sunar.

## Kurulum

1. Repoyu bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/Furkan-Demircan/tsToMp4.git
   cd tsToMp4
   ```

## Kullanım

Betiği Python ile çalıştırın:
```bash
python ts-to-mp4.py
```

Açılan pencereden dönüştürmek istediğiniz `.ts` dosyalarını seçin. Dönüştürülen dosyalar, orijinal dosyalarınızın bulunduğu konuma `.mp4` uzantısıyla otomatik olarak kaydedilecektir.
