"""
Exemplos de uso do Sistema de Assistência Virtual
"""

from modules.tts_module import TTSModule
from modules.stt_module import STTModule
from modules.virtual_assistant import VirtualAssistant
from utils.helpers import process_command
import time

def exemplo_tts_basico():
    """Exemplo básico de uso do módulo TTS"""
    print("=== Exemplo TTS Básico ===")
    
    tts = TTSModule()
    
    # Falar texto simples
    tts.speak("Olá! Este é um exemplo de conversão de texto em fala.")
    
    # Alterar velocidade
    tts.change_voice_rate(100)
    tts.speak("Esta é uma fala mais lenta.")
    
    tts.change_voice_rate(200)
    tts.speak("Esta é uma fala mais rápida.")
    
    # Voltar ao normal
    tts.change_voice_rate(150)
    
    print("Exemplo TTS concluído!\n")

def exemplo_stt_basico():
    """Exemplo básico de uso do módulo STT"""
    print("=== Exemplo STT Básico ===")
    
    stt = STTModule()
    
    print("Diga algo quando solicitado...")
    text = stt.listen_once()
    
    if text:
        print(f"Você disse: {text}")
        
        # Responder com TTS
        tts = TTSModule()
        tts.speak(f"Você disse: {text}")
    else:
        print("Nenhum texto foi reconhecido")
    
    print("Exemplo STT concluído!\n")

def exemplo_comandos_automaticos():
    """Exemplo de comandos automatizados"""
    print("=== Exemplo de Comandos Automatizados ===")
    
    comandos = [
        "Que horas são",
        "Qual é a data de hoje",
        "Pesquisar inteligência artificial no Wikipedia",
        "Abrir YouTube",
        "Onde fica a farmácia mais próxima"
    ]
    
    for comando in comandos:
        print(f"\nExecutando: {comando}")
        resposta = process_command(comando)
        print(f"Resposta: {resposta}")
        
        # Falar resposta
        tts = TTSModule()
        tts.speak(resposta)
        
        time.sleep(2)  # Pausa entre comandos
    
    print("Exemplo de comandos concluído!\n")

def exemplo_assistente_completo():
    """Exemplo do assistente virtual completo"""
    print("=== Exemplo do Assistente Virtual Completo ===")
    
    # Criar assistente
    assistant = VirtualAssistant("Meu Assistente")
    
    print("Iniciando modo demonstração...")
    assistant.demo_mode()
    
    print("Exemplo do assistente concluído!\n")

def exemplo_personalizado():
    """Exemplo de uso personalizado"""
    print("=== Exemplo Personalizado ===")
    
    # Criar módulos
    tts = TTSModule()
    stt = STTModule()
    
    # Configurar
    tts.change_voice_rate(120)
    tts.change_volume(0.8)
    
    # Sequência personalizada
    tts.speak("Iniciando sequência personalizada")
    
    # Escutar comando
    print("Diga um comando personalizado...")
    comando = stt.listen_once()
    
    if comando:
        print(f"Comando recebido: {comando}")
        
        # Processar e responder
        resposta = process_command(comando)
        tts.speak(resposta)
        
        # Executar ação baseada no comando
        if "youtube" in comando.lower():
            tts.speak("Abrindo YouTube no navegador")
            # Aqui você pode adicionar lógica personalizada
        
        elif "hora" in comando.lower():
            from utils.helpers import get_current_time
            hora = get_current_time()
            tts.speak(f"São {hora}")
    
    print("Exemplo personalizado concluído!\n")

def main():
    """Função principal para executar exemplos"""
    print("EXEMPLOS DE USO DO SISTEMA DE ASSISTÊNCIA VIRTUAL")
    print("=" * 60)
    
    print("Escolha um exemplo:")
    print("1. TTS Básico")
    print("2. STT Básico")
    print("3. Comandos Automatizados")
    print("4. Assistente Completo")
    print("5. Uso Personalizado")
    print("6. Todos os exemplos")
    print("7. Sair")
    
    try:
        escolha = input("\nEscolha (1-7): ").strip()
        
        if escolha == "1":
            exemplo_tts_basico()
        elif escolha == "2":
            exemplo_stt_basico()
        elif escolha == "3":
            exemplo_comandos_automaticos()
        elif escolha == "4":
            exemplo_assistente_completo()
        elif escolha == "5":
            exemplo_personalizado()
        elif escolha == "6":
            exemplo_tts_basico()
            exemplo_stt_basico()
            exemplo_comandos_automaticos()
            exemplo_assistente_completo()
            exemplo_personalizado()
        elif escolha == "7":
            print("Encerrando exemplos...")
        else:
            print("Opção inválida!")
            
    except KeyboardInterrupt:
        print("\nExemplos interrompidos pelo usuário")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()
