@echo off
echo ========================================
echo   INSTALADOR DO SISTEMA DE ASSISTENCIA
echo   VIRTUAL COM PLN - WINDOWS
echo ========================================
echo.

echo Instalando dependencias Python...
pip install -r requirements.txt

echo.
echo Verificando instalacao...
python -c "import speech_recognition, pyttsx3, pyaudio, wikipedia, requests, geopy; print('Todas as dependencias foram instaladas com sucesso!')"

echo.
echo ========================================
echo   INSTALACAO CONCLUIDA!
echo ========================================
echo.
echo Para executar o sistema:
echo   python main.py
echo.
echo Para testar modulos individuais:
echo   python modules/tts_module.py
echo   python modules/stt_module.py
echo   python modules/virtual_assistant.py
echo.
pause
