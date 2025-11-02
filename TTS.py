import os
import argparse
import importlib
from pathlib import Path
import urllib.request


def download_dicta_model():
    url = "https://github.com/thewh1teagle/dicta-onnx/releases/download/model-files-v1.0/dicta-1.0.onnx"
    filename = "dicta-1.0.onnx"

    if not os.path.exists(filename):
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(url, filename)
        print("Download complete!")
    else:
        print(f"{filename} already exists — skipping download.")


def main():
    download_dicta_model()
    
    parser = argparse.ArgumentParser(description="Generate audio files from text CSV using a clone voice.")

    # CSV input
    parser.add_argument(
        "-i", "--input-csv",
        type=Path,
        required=True,
        help="Path to CSV file containing texts and output filenames"
    )

    # Clone voice audio file
    parser.add_argument(
        "-v", "--voice-file",
        type=Path,
        required=True,
        help="Path to the clone voice audio file (e.g., WAV or MP3)"
    )

    # Output directory
    parser.add_argument(
        "-o", "--output-dir",
        type=Path,
        default='out',
        help="Directory where generated audio files will be saved"
    )

    parser.add_argument(
        "-m", "--method",
        type=str,
        default='chatterbox',
        help="Which method (library) to use for audio generating ('chatterbox' / 'google-chatterbox')"
    )

    args = parser.parse_args()

    # Access values
    input_csv = args.input_csv
    voice_file = args.voice_file
    output_dir = args.output_dir

    method_module = importlib.import_module(f'TTS-{args.method}')
    method_module.main(input_csv, voice_file, output_dir)


if __name__ == "__main__":
    main()