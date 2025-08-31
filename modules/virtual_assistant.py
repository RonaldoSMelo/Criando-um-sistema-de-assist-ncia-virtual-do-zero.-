"""
Módulo principal do Assistente Virtual
Integra TTS, STT e funcionalidades automatizadas
"""

import time
import threading
from typing import Optional
from .tts_module import TTSModule
from .stt_module import STTModule
from utils.helpers import process_command

class VirtualAssistant:
    def __init__(self, name="Assistente Virtual"):
        """
        Inicializa o assistente virtual
        
        Args:
            name (str): Nome do assistente
        """
        self.name = name
        self.is_active = False
        self.tts = TTSModule()
        self.stt = STTModule()
        
        # Configurar voz de boas-vindas
        self.tts.speak(f"Olá! Eu sou o {name}. Como posso ajudá-lo hoje?")
        
        # Comandos de ativação
        self.wake_words = [
            "olá", "oi", "ei", "assistente", "ajuda", 
            "hey", "hello", "wake up", "despertar"
        ]
        
        # Comandos de desativação
        self.stop_words = [
            "sair", "encerrar", "parar", "tchau", "adeus",
            "stop", "exit", "quit", "desligar"
        ]
    
    def start(self):
        """Inicia o assistente virtual"""
        self.is_active = True
        print(f"{self.name} ativado! Diga 'sair' para encerrar.")
        
        # Falar mensagem de boas-vindas
        self.tts.speak("Assistente ativado e pronto para uso!")
        
        try:
            while self.is_active:
                # Escutar por comando de ativação
                print("\nAguardando comando de ativação...")
                activation_text = self.stt.listen_once(timeout=10)
                
                if activation_text:
                    activation_text_lower = activation_text.lower()
                    
                    # Verificar se é comando de ativação
                    if any(word in activation_text_lower for word in self.wake_words):
                        print("Comando de ativação detectado!")
                        self._handle_conversation()
                    
                    # Verificar se é comando de parada
                    elif any(word in activation_text_lower for word in self.stop_words):
                        print("Comando de parada detectado!")
                        self.stop()
                        break
                
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\nInterrompido pelo usuário")
            self.stop()
        except Exception as e:
            print(f"Erro no assistente: {e}")
            self.stop()
    
    def _handle_conversation(self):
        """Gerencia uma conversa com o usuário"""
        print("Conversa iniciada. Diga 'sair' para encerrar a conversa.")
        
        try:
            while self.is_active:
                # Escutar comando do usuário
                print("\nOuvindo comando...")
                command_text = self.stt.listen_once(timeout=8)
                
                if not command_text:
                    print("Nenhum comando detectado. Encerrando conversa.")
                    break
                
                command_text_lower = command_text.lower()
                
                # Verificar se deve encerrar conversa
                if any(word in command_text_lower for word in self.stop_words):
                    print("Conversa encerrada pelo usuário")
                    break
                
                # Processar comando
                print(f"Processando comando: {command_text}")
                response = process_command(command_text)
                
                # Responder com voz
                print(f"Resposta: {response}")
                self.tts.speak(response)
                
                # Pequena pausa para não sobrecarregar
                time.sleep(1)
                
        except Exception as e:
            print(f"Erro na conversa: {e}")
            self.tts.speak("Desculpe, ocorreu um erro. Tente novamente.")
    
    def stop(self):
        """Para o assistente virtual"""
        self.is_active = False
        self.tts.speak("Assistente desativado. Até logo!")
        print(f"{self.name} desativado.")
    
    def demo_mode(self):
        """Modo demonstração com comandos pré-definidos"""
        print("=== Modo Demonstração ===")
        
        demo_commands = [
            "Que horas são",
            "Qual é a data de hoje",
            "Pesquisar Python no Wikipedia",
            "Abrir YouTube",
            "Onde fica a farmácia mais próxima",
            "Sair"
        ]
        
        print("Comandos de demonstração:")
        for i, cmd in enumerate(demo_commands, 1):
            print(f"  {i}. {cmd}")
        
        print("\nIniciando demonstração...")
        self.tts.speak("Iniciando modo demonstração")
        
        for cmd in demo_commands:
            if not self.is_active:
                break
                
            print(f"\n--- Executando: {cmd} ---")
            response = process_command(cmd)
            print(f"Resposta: {response}")
            
            # Falar resposta
            self.tts.speak(response)
            
            # Pausa entre comandos
            time.sleep(2)
        
        print("=== Demonstração concluída ===")
    
    def interactive_mode(self):
        """Modo interativo para teste manual"""
        print("=== Modo Interativo ===")
        print("Digite comandos manualmente (ou 'sair' para encerrar):")
        
        try:
            while self.is_active:
                command = input("\nDigite um comando: ").strip()
                
                if not command:
                    continue
                
                if command.lower() in self.stop_words:
                    break
                
                # Processar comando
                response = process_command(command)
                print(f"Resposta: {response}")
                
                # Falar resposta
                self.tts.speak(response)
                
        except KeyboardInterrupt:
            print("\nModo interativo interrompido")
    
    def voice_mode(self):
        """Modo de voz ativado por comando"""
        print("=== Modo de Voz ===")
        print("Diga 'assistente' para ativar, 'sair' para encerrar")
        
        self.start()

def main():
    """Função principal para executar o assistente"""
    print("=== Sistema de Assistência Virtual ===")
    print("Escolha o modo de operação:")
    print("1. Modo de Voz (reconhecimento de fala)")
    print("2. Modo Interativo (digitação manual)")
    print("3. Modo Demonstração (comandos automáticos)")
    print("4. Sair")
    
    try:
        choice = input("\nEscolha (1-4): ").strip()
        
        assistant = VirtualAssistant()
        
        if choice == "1":
            assistant.voice_mode()
        elif choice == "2":
            assistant.interactive_mode()
        elif choice == "3":
            assistant.demo_mode()
        elif choice == "4":
            print("Encerrando...")
        else:
            print("Opção inválida. Executando modo de voz padrão.")
            assistant.voice_mode()
            
    except KeyboardInterrupt:
        print("\nPrograma interrompido pelo usuário")
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()
