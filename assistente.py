import os
import webbrowser
import tempfile
import speech_recognition as sr
import sounddevice as sd
import scipy.io.wavfile as wav
from gtts import gTTS
import wikipedia

# Configura o idioma padrão da Wikipedia para Português
wikipedia.set_lang("pt")


# ==========================================
# MÓDULO 1: Text-to-Speech (TTS - Fala)
# ==========================================
def falar(texto):
    """Converte o texto digitado/gerado em fala utilizando gTTS."""
    print(f"\n🤖 Assistente: {texto}")
    
    tts = gTTS(text=texto, lang='pt-br', slow=False)
    arquivo_audio = "resposta_assistente.mp3"
    tts.save(arquivo_audio)
    
    # Executa o áudio no Windows
    os.system(f"start {arquivo_audio}")


# ==========================================
# MÓDULO 2: Speech-to-Text (STT - Escuta)
# ==========================================
def ouvir_microfone(duracao=5):
    """Grava o áudio do microfone por N segundos e converte em texto."""
    recognizer = sr.Recognizer()
    taxa_amostragem = 44100

    print("\n🎙️ Ouvindo... Pode falar!")
    
    # Grava o som do microfone usando sounddevice
    gravacao = sd.rec(int(duracao * taxa_amostragem), samplerate=taxa_amostragem, channels=1, dtype='int16')
    sd.wait()
    print("⏳ Processando o que você falou...")

    # Salva temporariamente em um arquivo WAV
    arquivo_temp = os.path.join(tempfile.gettempdir(), "audio_input.wav")
    wav.write(arquivo_temp, taxa_amostragem, gravacao)

    # Converte o áudio WAV para texto
    with sr.AudioFile(arquivo_temp) as source:
        audio = recognizer.record(source)
        try:
            texto = recognizer.recognize_google(audio, language="pt-BR")
            print(f"👤 Você disse: '{texto}'")
            return texto.lower()
        except sr.UnknownValueError:
            falar("Desculpe, não consegui entender o que você falou.")
            return ""
        except sr.RequestError as e:
            falar("Houve um erro no serviço de reconhecimento de voz.")
            return ""


# ==========================================
# MÓDULO 3: Automação e Execução de Comandos
# ==========================================
def processar_comando(comando):
    """Analisador de intenções base do assistente."""
    if not comando:
        return True

    # Comando 1: Pesquisa na Wikipedia
    if "pesquisar" in comando or "wikipedia" in comando:
        termo = comando.replace("pesquisar", "").replace("wikipedia", "").replace("no", "").replace("na", "").strip()
        if termo:
            falar(f"Pesquisando sobre {termo} na Wikipedia...")
            try:
                resumo = wikipedia.summary(termo, sentences=2)
                falar(resumo)
            except wikipedia.exceptions.PageError:
                falar(f"Não encontrei informações sobre {termo} na Wikipedia.")
            except wikipedia.exceptions.DisambiguationError:
                falar("Encontrei vários resultados. Tente ser mais específico.")
        else:
            falar("O que você gostaria de pesquisar na Wikipedia?")

    # Comando 2: Abrir o YouTube
    elif "youtube" in comando:
        falar("Abrindo o YouTube no seu navegador...")
        webbrowser.open("https://www.youtube.com")

    # Comando 3: Localizar Farmácia mais próxima
    elif "farmácia" in comando or "farmacia" in comando:
        falar("Buscando as farmácias mais próximas no Google Maps...")
        webbrowser.open("https://www.google.com/maps/search/farmacia+mais+proxima")

    # Comando de encerramento
    elif "desligar" in comando or "parar" in comando or "sair" in comando:
        falar("Encerrando o assistente virtual. Até mais!")
        return False

    else:
        falar("Comando não reconhecido. Você pode pedir para abrir o YouTube, procurar farmácias ou pesquisar algo na Wikipedia.")

    return True


# ==========================================
# EXECUÇÃO PRINCIPAL
# ==========================================
if __name__ == "__main__":
    falar("Olá! Sou o seu assistente virtual. Como posso te ajudar hoje?")
    
    executando = True
    while executando:
        comando_usuario = ouvir_microfone(duracao=6)
        executando = processar_comando(comando_usuario)