"""
Módulo Speech-to-Text (STT) para conversão de fala em texto
"""

import speech_recognition as sr
import time
import threading
from typing import Optional, Callable

class STTModule:
    def __init__(self, language='pt-BR', energy_threshold=4000, pause_threshold=0.8):
        """
        Inicializa o módulo STT
        
        Args:
            language (str): Idioma para reconhecimento (padrão: pt-BR)
            energy_threshold (int): Limiar de energia para detecção de fala
            pause_threshold (float): Tempo de pausa para considerar fim da fala
        """
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = energy_threshold
        self.recognizer.pause_threshold = pause_threshold
        self.language = language
        
        # Configurar microfone
        self.microphone = None
        self._setup_microphone()
    
    def _setup_microphone(self):
        """Configura o microfone padrão"""
        try:
            self.microphone = sr.Microphone()
            # Ajustar para ruído ambiente
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Microfone configurado com sucesso")
        except Exception as e:
            print(f"Erro ao configurar microfone: {e}")
            self.microphone = None
    
    def listen_once(self, timeout=5, phrase_time_limit=10) -> Optional[str]:
        """
        Escuta uma vez e retorna o texto reconhecido
        
        Args:
            timeout (int): Tempo máximo para começar a falar
            phrase_time_limit (int): Tempo máximo para uma frase
            
        Returns:
            str: Texto reconhecido ou None se falhar
        """
        if not self.microphone:
            print("Microfone não disponível")
            return None
        
        try:
            print("Ouvindo... (fale agora)")
            
            with self.microphone as source:
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout, 
                    phrase_time_limit=phrase_time_limit
                )
            
            print("Processando áudio...")
            
            # Reconhecer usando Google Speech Recognition
            text = self.recognizer.recognize_google(audio, language=self.language)
            print(f"Reconhecido: {text}")
            return text
            
        except sr.WaitTimeoutError:
            print("Timeout: Nenhuma fala detectada")
            return None
        except sr.UnknownValueError:
            print("Não foi possível entender o que foi dito")
            return None
        except sr.RequestError as e:
            print(f"Erro na API de reconhecimento: {e}")
            return None
        except Exception as e:
            print(f"Erro inesperado: {e}")
            return None
    
    def listen_continuous(self, callback: Callable[[str], None], stop_phrase="parar"):
        """
        Escuta continuamente e chama callback para cada frase reconhecida
        
        Args:
            callback (callable): Função chamada com o texto reconhecido
            stop_phrase (str): Frase para parar a escuta contínua
        """
        if not self.microphone:
            print("Microfone não disponível")
            return
        
        print(f"Escuta contínua ativada. Diga '{stop_phrase}' para parar.")
        
        try:
            while True:
                text = self.listen_once()
                
                if text:
                    text_lower = text.lower()
                    
                    # Verificar se deve parar
                    if stop_phrase.lower() in text_lower:
                        print("Comando de parada detectado")
                        break
                    
                    # Chamar callback
                    callback(text)
                
                time.sleep(0.1)  # Pequena pausa para não sobrecarregar
                
        except KeyboardInterrupt:
            print("Escuta contínua interrompida pelo usuário")
        except Exception as e:
            print(f"Erro na escuta contínua: {e}")
    
    def listen_with_retry(self, max_attempts=3, timeout=5) -> Optional[str]:
        """
        Tenta reconhecer fala com múltiplas tentativas
        
        Args:
            max_attempts (int): Número máximo de tentativas
            timeout (int): Timeout para cada tentativa
            
        Returns:
            str: Texto reconhecido ou None se falhar
        """
        for attempt in range(max_attempts):
            print(f"Tentativa {attempt + 1} de {max_attempts}")
            
            text = self.listen_once(timeout=timeout)
            if text:
                return text
            
            if attempt < max_attempts - 1:
                print("Tentando novamente...")
                time.sleep(1)
        
        print("Todas as tentativas falharam")
        return None
    
    def change_language(self, language):
        """Altera o idioma de reconhecimento"""
        self.language = language
        print(f"Idioma alterado para: {language}")
    
    def adjust_sensitivity(self, energy_threshold=None, pause_threshold=None):
        """Ajusta a sensibilidade do reconhecimento"""
        if energy_threshold is not None:
            self.recognizer.energy_threshold = energy_threshold
            print(f"Limiar de energia ajustado para: {energy_threshold}")
        
        if pause_threshold is not None:
            self.recognizer.pause_threshold = pause_threshold
            print(f"Limiar de pausa ajustado para: {pause_threshold}")
    
    def get_audio_devices(self):
        """Lista dispositivos de áudio disponíveis"""
        try:
            devices = sr.Microphone.list_microphone_names()
            return devices
        except Exception as e:
            print(f"Erro ao listar dispositivos: {e}")
            return []

def demo_stt():
    """Demonstração do módulo STT"""
    print("=== Demonstração do Módulo Speech-to-Text ===")
    
    stt = STTModule()
    
    print("1. Teste de escuta única...")
    print("Diga algo quando solicitado...")
    text = stt.listen_once()
    
    if text:
        print(f"Você disse: {text}")
    else:
        print("Nenhum texto foi reconhecido")
    
    print("\n2. Teste com múltiplas tentativas...")
    text = stt.listen_with_retry(max_attempts=2)
    
    if text:
        print(f"Reconhecido na segunda tentativa: {text}")
    
    print("\n3. Listando dispositivos de áudio...")
    devices = stt.get_audio_devices()
    for i, device in enumerate(devices):
        print(f"  {i}: {device}")
    
    print("\n4. Teste de escuta contínua...")
    print("Diga algumas frases. Diga 'parar' para encerrar.")
    
    def on_speech(text):
        print(f"Reconhecido: {text}")
    
    stt.listen_continuous(on_speech, stop_phrase="parar")
    
    print("=== Demonstração concluída ===")

if __name__ == "__main__":
    demo_stt()
