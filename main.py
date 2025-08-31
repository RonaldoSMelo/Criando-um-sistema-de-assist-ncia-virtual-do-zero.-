"""
Sistema de Assistência Virtual com PLN
Arquivo principal que integra todos os módulos
"""

import sys
import os

# Adicionar diretórios ao path para importações
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.virtual_assistant import VirtualAssistant
from modules.tts_module import TTSModule
from modules.stt_module import STTModule
from utils.helpers import process_command

def test_individual_modules():
    """Testa módulos individuais"""
    print("=== Testando Módulos Individuais ===\n")
    
    # Teste TTS
    print("1. Testando módulo TTS...")
    try:
        tts = TTSModule()
        tts.speak("Módulo TTS funcionando corretamente!")
        print("✓ Módulo TTS OK")
    except Exception as e:
        print(f"✗ Erro no módulo TTS: {e}")
    
    # Teste STT
    print("\n2. Testando módulo STT...")
    try:
        stt = STTModule()
        print("✓ Módulo STT inicializado")
        print("  (Teste de reconhecimento será feito no modo interativo)")
    except Exception as e:
        print(f"✗ Erro no módulo STT: {e}")
    
    # Teste Helpers
    print("\n3. Testando módulo Helpers...")
    try:
        test_response = process_command("Que horas são")
        print(f"✓ Módulo Helpers OK - Resposta: {test_response}")
    except Exception as e:
        print(f"✗ Erro no módulo Helpers: {e}")
    
    print("\n=== Teste de Módulos Concluído ===\n")

def show_menu():
    """Exibe menu principal"""
    print("\n" + "="*50)
    print("    SISTEMA DE ASSISTÊNCIA VIRTUAL COM PLN")
    print("="*50)
    print("Escolha uma opção:")
    print("1. Executar Assistente Virtual Completo")
    print("2. Testar Módulo TTS (Text-to-Speech)")
    print("3. Testar Módulo STT (Speech-to-Text)")
    print("4. Testar Módulo Helpers")
    print("5. Modo Demonstração")
    print("6. Modo Interativo")
    print("7. Sair")
    print("="*50)

def run_tts_test():
    """Executa teste do módulo TTS"""
    print("\n=== Teste do Módulo TTS ===")
    try:
        tts = TTSModule()
        
        print("Testando diferentes velocidades de fala...")
        tts.speak("Esta é a velocidade normal de fala.")
        
        tts.change_voice_rate(100)
        tts.speak("Esta é uma fala mais lenta.")
        
        tts.change_voice_rate(200)
        tts.speak("Esta é uma fala mais rápida.")
        
        tts.change_voice_rate(150)  # Voltar ao normal
        
        print("\nTestando fala não-bloqueante...")
        tts.speak("Esta fala não bloqueia o programa.", block=False)
        
        print("Aguardando fala terminar...")
        import time
        time.sleep(3)
        
        print("✓ Teste TTS concluído com sucesso!")
        
    except Exception as e:
        print(f"✗ Erro no teste TTS: {e}")

def run_stt_test():
    """Executa teste do módulo STT"""
    print("\n=== Teste do Módulo STT ===")
    try:
        stt = STTModule()
        
        print("Testando reconhecimento de fala...")
        print("Diga algo quando solicitado...")
        
        text = stt.listen_once()
        
        if text:
            print(f"✓ Texto reconhecido: {text}")
        else:
            print("✗ Nenhum texto foi reconhecido")
        
        print("\nTestando com múltiplas tentativas...")
        text = stt.listen_with_retry(max_attempts=2)
        
        if text:
            print(f"✓ Texto reconhecido na segunda tentativa: {text}")
        
        print("✓ Teste STT concluído!")
        
    except Exception as e:
        print(f"✗ Erro no teste STT: {e}")

def run_helpers_test():
    """Executa teste do módulo Helpers"""
    print("\n=== Teste do Módulo Helpers ===")
    
    test_commands = [
        "Que horas são",
        "Qual é a data de hoje",
        "Pesquisar Python no Wikipedia",
        "Abrir YouTube",
        "Onde fica a farmácia mais próxima",
        "Como está o clima"
    ]
    
    for cmd in test_commands:
        print(f"\nComando: {cmd}")
        try:
            response = process_command(cmd)
            print(f"Resposta: {response}")
        except Exception as e:
            print(f"Erro: {e}")
    
    print("✓ Teste Helpers concluído!")

def run_demo_mode():
    """Executa modo demonstração"""
    print("\n=== Modo Demonstração ===")
    try:
        assistant = VirtualAssistant()
        assistant.demo_mode()
    except Exception as e:
        print(f"Erro no modo demonstração: {e}")

def run_interactive_mode():
    """Executa modo interativo"""
    print("\n=== Modo Interativo ===")
    try:
        assistant = VirtualAssistant()
        assistant.interactive_mode()
    except Exception as e:
        print(f"Erro no modo interativo: {e}")

def main():
    """Função principal"""
    print("Inicializando Sistema de Assistência Virtual...")
    
    # Testar módulos primeiro
    test_individual_modules()
    
    while True:
        show_menu()
        
        try:
            choice = input("\nEscolha uma opção (1-7): ").strip()
            
            if choice == "1":
                print("\nIniciando Assistente Virtual Completo...")
                assistant = VirtualAssistant()
                assistant.voice_mode()
                
            elif choice == "2":
                run_tts_test()
                
            elif choice == "3":
                run_stt_test()
                
            elif choice == "4":
                run_helpers_test()
                
            elif choice == "5":
                run_demo_mode()
                
            elif choice == "6":
                run_interactive_mode()
                
            elif choice == "7":
                print("\nEncerrando Sistema de Assistência Virtual...")
                print("Obrigado por usar o sistema!")
                break
                
            else:
                print("\nOpção inválida! Escolha uma opção de 1 a 7.")
                
        except KeyboardInterrupt:
            print("\n\nPrograma interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"\nErro inesperado: {e}")
            print("Tente novamente ou escolha outra opção.")
        
        input("\nPressione Enter para continuar...")

if __name__ == "__main__":
    main()
