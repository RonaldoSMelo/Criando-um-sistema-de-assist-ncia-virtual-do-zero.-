#!/bin/bash

echo "========================================"
echo "  INSTALADOR DO SISTEMA DE ASSISTENCIA"
echo "  VIRTUAL COM PLN - LINUX/MAC"
echo "========================================"
echo

echo "Instalando dependencias Python..."
pip3 install -r requirements.txt

echo
echo "Verificando instalacao..."
python3 -c "import speech_recognition, pyttsx3, pyaudio, wikipedia, requests, geopy; print('Todas as dependencias foram instaladas com sucesso!')"

echo
echo "========================================"
echo "  INSTALACAO CONCLUIDA!"
echo "========================================"
echo
echo "Para executar o sistema:"
echo "  python3 main.py"
echo
echo "Para testar modulos individuais:"
echo "  python3 modules/tts_module.py"
echo "  python3 modules/stt_module.py"
echo "  python3 modules/virtual_assistant.py"
echo
echo "Pressione Enter para continuar..."
read
