import scipy
import numpy as np
import soundfile as sf
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM


# TODO : Change this audio path with the audio path of your choice
AUDIO_PATH = "download.mp3"



##### Step 1 : Speach to text
# Pipeline used for SpeachToText
pipe_stt = pipeline("automatic-speech-recognition", model="openai/whisper-small")

# Get test speach
audio_data, sample_rate = sf.read(AUDIO_PATH)

# If multi canal audio change it to mono
if len(audio_data.shape) > 1:
    audio_data = audio_data.mean(axis=1)

# Speach recognition and transformation into a texte
stt_result = pipe_stt(
    {"raw": audio_data.astype(np.float32), "sampling_rate": sample_rate},
    language='en',
)
stt_texte = stt_result["text"].strip()



##### Step 2 : text translation Eng to Fra
# Model used for translation
tokenizer_tr = AutoTokenizer.from_pretrained("google-t5/t5-small")
model_tr = AutoModelForSeq2SeqLM.from_pretrained("google-t5/t5-small")

# Translation from english to french
inputs_tr = tokenizer_tr("Translate English to French : " + stt_texte, return_tensors="pt")
tr_result = model_tr.generate(**inputs_tr, max_length=500)
dec_tr_result = tokenizer_tr.decode(tr_result[0], skip_special_tokens=True)



##### Step 3 : Text to speach
# Model used for TextToSpeach
pipe_tts = pipeline("text-to-speech", model="facebook/mms-tts-fra")

# Transformation of the french text into a speach
tts_result = pipe_tts(dec_tr_result)

# Save new audio into output file
scipy.io.wavfile.write("output.wav", rate=tts_result["sampling_rate"], data=tts_result["audio"].T)