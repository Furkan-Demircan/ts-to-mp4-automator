import tkinter as tk
from tkinter import filedialog
import subprocess
import os
import sys

def select_files():
    # Create and hide the main Tkinter window
    root = tk.Tk()
    root.withdraw() 
    
    # Open the file picker dialog (allows selecting multiple files)
    file_paths = filedialog.askopenfilenames(
        title="Select the .ts files to convert",
        filetypes=[("TS Video Files", "*.ts"), ("All Files", "*.*")]
    )
    return file_paths

def convert_ts_to_mp4(input_file):
    # Check whether the file has a .ts extension
    if not input_file.lower().endswith('.ts'):
        print(f"Skipping {input_file}: not a .ts file.")
        return

    # Build the .mp4 output filename
    base_name = os.path.splitext(input_file)[0]
    output_file = f"{base_name}.mp4"

    print(f"\nConverting: {os.path.basename(input_file)} -> {os.path.basename(output_file)}")
    
    # Resolve the full path to ffmpeg.exe in the Binaries folder
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ffmpeg_exe = os.path.join(script_dir, 'Binaries', 'ffmpeg.exe')
    
    if not os.path.exists(ffmpeg_exe):
        print(f"\nERROR: ffmpeg.exe not found. Make sure it exists at '{ffmpeg_exe}'.")
        return False
    
    # FFmpeg command: -c copy avoids re-encoding and only changes the container format. (Very fast)
    command = [ffmpeg_exe, '-i', input_file, '-c', 'copy', output_file]
    
    try:
        # Run the FFmpeg command
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Successfully converted: {os.path.basename(output_file)}")
    except FileNotFoundError:
        print("\nERROR: ffmpeg could not be executed.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"\nERROR: An error occurred while converting {os.path.basename(input_file)}:\n{e.stderr.decode('utf-8', errors='ignore')}")
        return False
    
    return True

def main():
    print("Please select the .ts files you want to convert from the dialog window...")
    files = select_files()
    
    if not files:
        print("No files were selected. Cancelling the operation.")
        return

    print(f"{len(files)} files selected in total. Starting conversion...\n")
    
    for file in files:
        success = convert_ts_to_mp4(file)
        if success is False: # Stop the process entirely if ffmpeg is unavailable
             break
        
    print("\nAll operations completed!")
    
    # Ask the user to press a key so the terminal does not close immediately
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
