# Text-to-Speech Audio Generator

This project generates audio files from a CSV file containing text and filenames, using either **Chatterbox** or a combination of **Google TTS + Chatterbox**.  


## **Usage**

Run the program from the command line:

```bash
# Clone the repository
git clone https://github.com/elimeshi/Hebrew-TTS
cd Hebrew-TTS

# Install dependencies
pip install -r requirements.txt

# Run the program
python TTS.py -i <input_csv> -v <voice_file> -o <output_path> -m <method>
```


### **Arguments**

| Argument | Description                                                                                                                                                                                                            |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-i`     | Path to the input CSV file. The CSV should have rows where the first column is the Hebrew text and the second column is the filename (without extension).                                                              |
| `-v`     | Path to the cloned voice audio file.                                                                                                                                                                                   |
| `-o`     | Output directory where the generated audio files will be saved *(default: `out`)*.                                                                                                                                                        |
| `-m`     | Method of generating audio. Options:<br>• `chatterbox` *(default)* – uses Chatterbox for both TTS and voice cloning.<br>• `google-chatterbox` – uses Google TTS for speech synthesis and Chatterbox for voice cloning. |



## **Google TTS Setup**

If you want to use the `google-chatterbox` method:

1. Create a **Google Cloud service account** with **Text-to-Speech API enabled**.
2. Download the service account JSON key file.
3. Rename the file to: `gen-lang-client.json'
4. Place it in the root folder of the project (same location as `TTS.py`).


## **Example**

```bash
python TTS.py -i example.csv -v voice.wav -o output/ -m google-chatterbox
```

This will generate audio files in the `output/` folder using Google TTS for speech synthesis and Chatterbox for voice cloning.


## **Notes**

* Ensure all paths use the correct OS format (e.g., Windows paths with `\` or use raw strings).
* The program automatically handles file naming by combining the CSV filename and the voice file stem.
* Deleting `__pycache__` is safe if you want to clean compiled Python files.
