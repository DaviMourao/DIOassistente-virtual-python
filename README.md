# 🎙️ Assistente Virtual em Python (PLN)

Este repositório contém o projeto prático "Criando um sistema de assistência virtual do zero", desenvolvido durante o bootcamp de Machine Learning da DIO.

O objetivo do projeto é construir um assistente de voz funcional utilizando **Processamento de Linguagem Natural (PLN)** para converter áudio em texto, texto em áudio e automatizar tarefas básicas no sistema operacional.

## 🛠️ Arquitetura e Tecnologias

O assistente foi estruturado em três módulos principais:

1. **Módulo Text-to-Speech (TTS):** Utiliza a biblioteca `gTTS` (Google Text-to-Speech) para converter as respostas de texto do assistente em arquivos de áudio naturais reproduzidos pelo sistema.
2. **Módulo Speech-to-Text (STT):** Captura a voz do usuário através do microfone e realiza a transcrição em tempo real em português (pt-BR). Para garantir compatibilidade no Windows sem a necessidade de compiladores C++ externos (como o Microsoft Build Tools), a captura de áudio foi otimizada utilizando as bibliotecas `sounddevice` e `scipy.io.wavfile` integradas ao `SpeechRecognition`.
3. **Módulo de Automação:** Analisa o texto transcrito em busca de palavras-chave e dispara rotinas pré-programadas usando as bibliotecas nativas `os` e `webbrowser`, além da API do `wikipedia`.

## 🚀 Comandos Suportados

Ao iniciar o script, você pode dizer os seguintes comandos:

* 📺 **"Abrir YouTube"**: Abre o navegador padrão na página inicial do YouTube.
* 📍 **"Qual a farmácia mais próxima?"**: Abre o Google Maps com uma busca filtrada pelas farmácias da região.
* 📖 **"Pesquisar [assunto] na Wikipedia"**: Realiza uma busca na Wikipedia, faz a leitura das duas primeiras sentenças do artigo e converte em áudio.
* 🛑 **"Desligar" / "Sair"**: Encerra o loop de execução do assistente.

## 📋 Como executar o projeto

Certifique-se de ter o Python instalado e um microfone funcional configurado no seu sistema.

1. Clone este repositório.
2. Crie um ambiente virtual (`python -m venv venv`) e ative-o.
3. Instale as dependências executando:
   ```bash
   pip install -r requirements.txt