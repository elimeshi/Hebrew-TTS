import os
import sys
import pandas as pd
from google.cloud import texttospeech
from google.oauth2 import service_account
import torch
import soundfile as sf
from chatterbox.vc import ChatterboxVC

credentials = service_account.Credentials.from_service_account_file('gen-lang-client.json')

def synthesize_hebrew(text, file_name, voice_name='he-IL-Standard-B', language='he-IL'):
    client = texttospeech.TextToSpeechClient(credentials=credentials)
    synthesis_input = texttospeech.SynthesisInput(text=text)
    voice = texttospeech.VoiceSelectionParams(language_code=language, name=voice_name)
    audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)
    response = client.synthesize_speech(input=synthesis_input, voice=voice, audio_config=audio_config)
    with open(file_name, 'wb') as out:
        out.write(response.audio_content)
    print(f'Wrote audio to {file_name}')


def prepare_cloning_model():
    # Automatically detect the best available device
    if torch.cuda.is_available():
        device = "cuda"
    elif torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"

    print(f"Using device: {device}")

    return ChatterboxVC.from_pretrained(device)



def clone_voice(model, audio_file, voice_audio_file, output_path):
    wav = model.generate(
        audio=audio_file,
        target_voice_path=voice_audio_file,
    )
    path = audio_file.rsplit('.', 1)[0] + '_' + voice_audio_file.name
    path = path if not output_path else os.path.join(output_path, path)
    sf.write(path, wav.cpu().numpy().squeeze(), model.sr)
    print(f'Cloned {voice_audio_file.stem} voice to {audio_file}')
    os.remove(audio_file)
    print(f'Removed original {audio_file}.')


def main(csv, voice_file, output_path):
    items = pd.read_csv(csv)
    model = prepare_cloning_model()
    for row in items.itertuples(index=False, name=None):
        text, file_name = row
        file_name += '.mp3'
        synthesize_hebrew(text, file_name)
        clone_voice(model, file_name, voice_file, output_path)


if __name__ == "__main__":
    if (len(sys.argv) < 2):
        print('No items specified.')
    else:
        main(sys.argv[1], '29_1.wav', sys.argv[2] if len(sys.argv) > 2 else '')