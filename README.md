# Sistema de Assistência Virtual com PLN

Este projeto implementa um sistema de assistência virtual completo utilizando Processamento de Linguagem Natural (PLN) em Python.

## Funcionalidades

- **Text-to-Speech (TTS)**: Conversão de texto em áudio
- **Speech-to-Text (STT)**: Conversão de fala em texto
- **Comandos de Voz**: Execução automática de funções através de comandos de voz
  - Pesquisa no Wikipedia
  - Abertura do YouTube
  - Localização de farmácias próximas

## Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd sistema-assistencia-virtual
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente (opcional):
```bash
cp .env.example .env
# Edite o arquivo .env com suas chaves de API
```

## Uso

### Executar o sistema completo:
```bash
python main.py
```

### Executar módulos individuais:
```bash
# Text-to-Speech
python modules/tts_module.py

# Speech-to-Text
python modules/stt_module.py

# Assistente Virtual
python modules/virtual_assistant.py
```

## Estrutura do Projeto

```
├── main.py                 # Arquivo principal
├── modules/               # Módulos do sistema
│   ├── __init__.py
│   ├── tts_module.py     # Text-to-Speech
│   ├── stt_module.py     # Speech-to-Text
│   └── virtual_assistant.py # Assistente principal
├── utils/                 # Utilitários
│   ├── __init__.py
│   └── helpers.py
├── requirements.txt       # Dependências
└── README.md            # Documentação
```

## Comandos de Voz Disponíveis

- "Pesquisar [termo] no Wikipedia"
- "Abrir YouTube"
- "Onde fica a farmácia mais próxima"
- "Que horas são"
- "Qual é a data de hoje"
- "Sair" ou "Encerrar"

## Tecnologias Utilizadas

- **SpeechRecognition**: Reconhecimento de fala
- **pyttsx3**: Síntese de fala
- **pyaudio**: Captura de áudio
- **wikipedia**: Pesquisas na Wikipedia
- **geopy**: Geocodificação e cálculos de distância
- **requests**: Requisições HTTP

## Contribuição

Sinta-se à vontade para contribuir com melhorias e novas funcionalidades!


