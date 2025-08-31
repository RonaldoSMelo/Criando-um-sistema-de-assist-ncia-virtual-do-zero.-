"""
Arquivo de teste para verificar se o sistema está funcionando
"""

def test_imports():
    """Testa se todas as importações estão funcionando"""
    print("=== Testando Importações ===")
    
    try:
        import speech_recognition
        print("✓ SpeechRecognition importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar SpeechRecognition: {e}")
    
    try:
        import pyttsx3
        print("✓ pyttsx3 importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar pyttsx3: {e}")
    
    try:
        import pyaudio
        print("✓ pyaudio importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar pyaudio: {e}")
    
    try:
        import wikipedia
        print("✓ wikipedia importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar wikipedia: {e}")
    
    try:
        import requests
        print("✓ requests importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar requests: {e}")
    
    try:
        import geopy
        print("✓ geopy importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar geopy: {e}")
    
    print()

def test_modules():
    """Testa se os módulos podem ser importados"""
    print("=== Testando Módulos ===")
    
    try:
        from modules.tts_module import TTSModule
        print("✓ Módulo TTS importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar módulo TTS: {e}")
    
    try:
        from modules.stt_module import STTModule
        print("✓ Módulo STT importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar módulo STT: {e}")
    
    try:
        from modules.virtual_assistant import VirtualAssistant
        print("✓ Módulo VirtualAssistant importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar módulo VirtualAssistant: {e}")
    
    try:
        from utils.helpers import process_command
        print("✓ Módulo Helpers importado com sucesso")
    except ImportError as e:
        print(f"✗ Erro ao importar módulo Helpers: {e}")
    
    print()

def test_basic_functionality():
    """Testa funcionalidades básicas"""
    print("=== Testando Funcionalidades Básicas ===")
    
    try:
        from utils.helpers import get_current_time, get_current_date
        
        time_str = get_current_time()
        date_str = get_current_date()
        
        print(f"✓ Hora atual: {time_str}")
        print(f"✓ Data atual: {date_str}")
        
    except Exception as e:
        print(f"✗ Erro ao testar funcionalidades básicas: {e}")
    
    try:
        from utils.helpers import open_youtube
        print("✓ Função open_youtube disponível")
    except Exception as e:
        print(f"✗ Erro ao testar open_youtube: {e}")
    
    print()

def main():
    """Função principal de teste"""
    print("SISTEMA DE ASSISTÊNCIA VIRTUAL - TESTE DE SISTEMA")
    print("=" * 50)
    print()
    
    test_imports()
    test_modules()
    test_basic_functionality()
    
    print("=" * 50)
    print("TESTE CONCLUÍDO!")
    print()
    print("Se todos os testes passaram (✓), o sistema está funcionando.")
    print("Se algum teste falhou (✗), verifique as dependências.")
    print()
    print("Para executar o sistema completo:")
    print("  python main.py")

if __name__ == "__main__":
    main()
