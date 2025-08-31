"""
Módulo Text-to-Speech (TTS) para conversão de texto em áudio
"""

import pyttsx3
import threading
import time

class TTSModule:
    def __init__(self, voice_rate=150, voice_volume=0.9):
        """
        Inicializa o módulo TTS
        
        Args:
            voice_rate (int): Velocidade da fala (padrão: 150)
            voice_volume (float): Volume da fala (0.0 a 1.0)
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', voice_rate)
        self.engine.setProperty('volume', voice_volume)
        
        # Configurar voz em português se disponível
        self._setup_portuguese_voice()
    
    def _setup_portuguese_voice(self):
        """Configura a voz em português se disponível"""
        voices = self.engine.getProperty('voices')
        
        # Tentar encontrar uma voz em português
        portuguese_voice = None
        for voice in voices:
            if 'portuguese' in voice.name.lower() or 'pt' in voice.id.lower():
                portuguese_voice = voice
                break
        
        if portuguese_voice:
            self.engine.setProperty('voice', portuguese_voice.id)
            print(f"Voz configurada: {portuguese_voice.name}")
        else:
            print("Voz em português não encontrada. Usando voz padrão.")
    
    def speak(self, text, block=True):
        """
        Converte texto em fala
        
        Args:
            text (str): Texto a ser convertido em fala
            block (bool): Se True, bloqueia até a fala terminar
        """
        if not text:
            return
        
        if block:
            self.engine.say(text)
            self.engine.runAndWait()
        else:
            # Executar em thread separada para não bloquear
            thread = threading.Thread(target=self._speak_thread, args=(text,))
            thread.daemon = True
            thread.start()
    
    def _speak_thread(self, text):
        """Thread interna para fala não-bloqueante"""
        self.engine.say(text)
        self.engine.runAndWait()
    
    def stop(self):
        """Para a fala atual"""
        self.engine.stop()
    
    def change_voice_rate(self, rate):
        """Altera a velocidade da fala"""
        self.engine.setProperty('rate', rate)
    
    def change_volume(self, volume):
        """Altera o volume da fala"""
        if 0.0 <= volume <= 1.0:
            self.engine.setProperty('volume', volume)
        else:
            print("Volume deve estar entre 0.0 e 1.0")
    
    def get_available_voices(self):
        """Retorna lista de vozes disponíveis"""
        voices = self.engine.getProperty('voices')
        return [(voice.id, voice.name, voice.languages) for voice in voices]
    
    def set_voice(self, voice_id):
        """Define uma voz específica"""
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if voice.id == voice_id:
                self.engine.setProperty('voice', voice_id)
                print(f"Voz alterada para: {voice.name}")
                return True
        print(f"Voz com ID '{voice_id}' não encontrada")
        return False

def demo_tts():
    """Demonstração do módulo TTS"""
    print("=== Demonstração do Módulo Text-to-Speech ===")
    
    tts = TTSModule()
    
    # Exemplos de uso
    print("1. Falando texto simples...")
    tts.speak("Olá! Este é um teste do módulo de conversão de texto em fala.")
    
    print("2. Falando com velocidade alterada...")
    tts.change_voice_rate(100)
    tts.speak("Esta é uma fala mais lenta.")
    
    print("3. Falando com velocidade normal...")
    tts.change_voice_rate(150)
    tts.speak("Esta é a velocidade normal.")
    
    print("4. Falando em thread separada...")
    tts.speak("Esta fala não bloqueia o programa principal.", block=False)
    
    print("5. Aguardando fala terminar...")
    time.sleep(3)
    
    print("6. Mostrando vozes disponíveis...")
    voices = tts.get_available_voices()
    for i, (voice_id, voice_name, languages) in enumerate(voices):
        print(f"  {i+1}. {voice_name} ({voice_id})")
    
    print("7. Teste final...")
    tts.speak("Demonstração concluída! Obrigado por testar o módulo TTS.")
    
    print("=== Demonstração concluída ===")

if __name__ == "__main__":
    demo_tts()
