import speech_recognition as sr
import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile
import os

def ouvir_microfone():
    recognizer = sr.Recognizer()
    taxa_amostragem = 44100  # 44.1kHz
    duracao_segundos = 5     # Grava por 5 segundos

    print("\n🎙️ Gravando por 5 segundos... Pode falar!")

    # Grava o áudio do microfone usando sounddevice
    gravacao = sd.rec(int(duracao_segundos * taxa_amostragem), samplerate=taxa_amostragem, channels=1, dtype='int16')
    sd.wait()  # Aguarda a gravação terminar
    print("⏳ Processando sua fala...")

    # Salva em um arquivo .wav temporário
    arquivo_temp = os.path.join(tempfile.gettempdir(), "temp_audio.wav")
    wav.write(arquivo_temp, taxa_amostragem, gravacao)

    # Passa o arquivo .wav para o SpeechRecognition
    with sr.AudioFile(arquivo_temp) as source:
        audio = recognizer.record(source)
        try:
            texto = recognizer.recognize_google(audio, language="pt-BR")
            print(f"✅ Você disse: '{texto}'")
            return texto
        except sr.UnknownValueError:
            print("❌ Não entendi o que você falou.")
        except sr.RequestError as e:
            print(f"❌ Erro no serviço de reconhecimento: {e}")

    return ""

if __name__ == "__main__":
    ouvir_microfone()