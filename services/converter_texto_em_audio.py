
from gtts import gTTS
import os


def converter_texto_em_audio(texto):
  tts = gTTS(texto, lang='pt')
  tts.save("output.ogg")




"""from str2speech.speaker import Speaker

speaker = Speaker("Zyphra/Zonos-v0.1-transformer")
speaker.text_to_speech("Texto a ser lido", "saida.wav", speaker_wav="modelo_voz_br.wav")
"""