# tsToMp4

[![Turkish](https://img.shields.io/badge/Language-Turkish-red.svg)](README.tr.md)

A fast, simple, and dependency-free Python script with a graphical user interface (built with Tkinter) to convert `.ts` video files to `.mp4` format. The conversion is done via stream copying, meaning it's incredibly fast and there is zero loss of quality.

FFmpeg is now **embedded** in the project through the `Binaries` folder. You don't have to install or configure FFmpeg on your system manually!

## Features
- **Batch Processing**: Select and convert multiple `.ts` files at once.
- **Lightning Fast**: Uses `-c copy` so video and audio streams are copied without re-encoding.
- **Embedded FFmpeg**: Automatically fetches and uses the `ffmpeg.exe` binary located in the `Binaries` folder.
- **User Friendly**: A simple file selection dialog powered by Tkinter.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Furkan-Demircan/tsToMp4.git
   cd tsToMp4
   ```

## Usage

Simply run the script using Python:
```bash
python ts-to-mp4.py
```

A file dialog will appear. Select the `.ts` files you want to convert. The script will process them one by one and save the `.mp4` files in the same directory as the original files.
