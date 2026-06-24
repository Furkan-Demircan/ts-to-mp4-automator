import tkinter as tk
from tkinter import filedialog
import subprocess
import os
import sys

def select_files():
    # Tkinter ana penceresini oluştur ve gizle
    root = tk.Tk()
    root.withdraw() 
    
    # Dosya seçme penceresini aç (Birden fazla dosya seçimine izin verir)
    file_paths = filedialog.askopenfilenames(
        title="Dönüştürülecek .ts dosyalarını seçin",
        filetypes=[("TS Video Dosyaları", "*.ts"), ("Tüm Dosyalar", "*.*")]
    )
    return file_paths

def convert_ts_to_mp4(input_file):
    # Dosyanın .ts olup olmadığını kontrol et
    if not input_file.lower().endswith('.ts'):
        print(f"Atlanıyor {input_file}: .ts uzantılı bir dosya değil.")
        return

    # Çıktı dosyası için .mp4 uzantılı ismi oluştur
    base_name = os.path.splitext(input_file)[0]
    output_file = f"{base_name}.mp4"

    print(f"\nDönüştürülüyor: {os.path.basename(input_file)} -> {os.path.basename(output_file)}")
    
    # Binaries klasörü içindeki ffmpeg.exe'nin tam yolunu belirliyoruz
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ffmpeg_exe = os.path.join(script_dir, 'Binaries', 'ffmpeg.exe')
    
    if not os.path.exists(ffmpeg_exe):
        print(f"\nHATA: ffmpeg.exe bulunamadı. Lütfen '{ffmpeg_exe}' konumunda olduğundan emin olun.")
        return False
    
    # FFmpeg komutu: -c copy parametresi ile video/ses yeniden kodlanmaz, sadece format değişir. (Çok hızlıdır)
    command = [ffmpeg_exe, '-i', input_file, '-c', 'copy', output_file]
    
    try:
        # FFmpeg komutunu çalıştır
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Başarıyla dönüştürüldü: {os.path.basename(output_file)}")
    except FileNotFoundError:
        print("\nHATA: ffmpeg uygulaması çalıştırılamadı.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"\nHATA: {os.path.basename(input_file)} dönüştürülürken bir hata oluştu:\n{e.stderr.decode('utf-8', errors='ignore')}")
        return False
    
    return True

def main():
    print("Lütfen açılan pencereden dönüştürmek istediğiniz .ts dosyalarını seçin...")
    files = select_files()
    
    if not files:
        print("Hiç dosya seçilmedi. İşlem iptal ediliyor.")
        return

    print(f"Toplam {len(files)} dosya seçildi. Dönüştürme işlemi başlıyor...\n")
    
    for file in files:
        success = convert_ts_to_mp4(file)
        if success is False: # Eğer ffmpeg yoksa işlemi tamamen durdur
             break
        
    print("\nTüm işlemler tamamlandı!")
    
    # Terminal hemen kapanmasın diye kullanıcıdan bir tuşa basmasını isteyelim
    input("Çıkmak için Enter'a basın...")

if __name__ == "__main__":
    main()
