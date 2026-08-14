import os
from gtts import gTTS

def falar(texto):
    print(f"🤖 Assistente: {texto}")
    
    # 1. Converte o texto em áudio usando o Google TTS (em português BR)
    tts = gTTS(text=texto, lang='pt-br', slow=False)
    
    # 2. Salva o arquivo temporário de áudio
    arquivo_audio = "fala_assistente.mp3"
    tts.save(arquivo_audio)
    
    # 3. Executa o áudio no Windows
    os.system(f"start {arquivo_audio}")

# Teste inicial
if __name__ == "__main__":
    falar("Olá! O seu ambiente de desenvolvimento está configurado e eu já consigo falar com você.")