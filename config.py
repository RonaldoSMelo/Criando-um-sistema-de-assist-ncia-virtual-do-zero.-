"""
Configurações centralizadas do Sistema de Assistência Virtual
"""

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class Config:
    """Configurações do sistema"""
    
    # Configurações de Áudio
    AUDIO_DEVICE_INDEX = int(os.getenv('AUDIO_DEVICE_INDEX', 0))
    VOICE_RATE = int(os.getenv('VOICE_RATE', 150))
    VOICE_VOLUME = float(os.getenv('VOICE_VOLUME', 0.9))
    
    # Configurações de Reconhecimento de Fala
    LANGUAGE = os.getenv('LANGUAGE', 'pt-BR')
    ENERGY_THRESHOLD = int(os.getenv('ENERGY_THRESHOLD', 4000))
    PAUSE_THRESHOLD = float(os.getenv('PAUSE_THRESHOLD', 0.8))
    
    # Configurações de Localização
    DEFAULT_LOCATION = os.getenv('DEFAULT_LOCATION', 'São Paulo, Brasil')
    
    # Configurações da Wikipedia
    WIKIPEDIA_LANGUAGE = os.getenv('WIKIPEDIA_LANGUAGE', 'pt')
    WIKIPEDIA_MAX_SENTENCES = int(os.getenv('WIKIPEDIA_MAX_SENTENCES', 3))
    
    # Configurações de Log
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'assistant.log')
    
    # Configurações do Assistente
    ASSISTANT_NAME = os.getenv('ASSISTANT_NAME', 'Assistente Virtual')
    WAKE_WORDS = [
        "olá", "oi", "ei", "assistente", "ajuda", 
        "hey", "hello", "wake up", "despertar"
    ]
    STOP_WORDS = [
        "sair", "encerrar", "parar", "tchau", "adeus",
        "stop", "exit", "quit", "desligar"
    ]
    
    # URLs e APIs
    YOUTUBE_URL = "https://www.youtube.com"
    WIKIPEDIA_BASE_URL = "https://pt.wikipedia.org"
    
    # Timeouts e Delays
    LISTEN_TIMEOUT = 10
    PHRASE_TIME_LIMIT = 10
    CONVERSATION_TIMEOUT = 8
    
    @classmethod
    def get_tts_config(cls):
        """Retorna configurações para o módulo TTS"""
        return {
            'voice_rate': cls.VOICE_RATE,
            'voice_volume': cls.VOICE_VOLUME
        }
    
    @classmethod
    def get_stt_config(cls):
        """Retorna configurações para o módulo STT"""
        return {
            'language': cls.LANGUAGE,
            'energy_threshold': cls.ENERGY_THRESHOLD,
            'pause_threshold': cls.PAUSE_THRESHOLD
        }
    
    @classmethod
    def get_assistant_config(cls):
        """Retorna configurações para o assistente"""
        return {
            'name': cls.ASSISTANT_NAME,
            'wake_words': cls.WAKE_WORDS,
            'stop_words': cls.STOP_WORDS
        }
    
    @classmethod
    def print_config(cls):
        """Imprime todas as configurações atuais"""
        print("=== CONFIGURAÇÕES DO SISTEMA ===")
        print(f"Assistente: {cls.ASSISTANT_NAME}")
        print(f"Idioma: {cls.LANGUAGE}")
        print(f"Localização padrão: {cls.DEFAULT_LOCATION}")
        print(f"Velocidade da voz: {cls.VOICE_RATE}")
        print(f"Volume da voz: {cls.VOICE_VOLUME}")
        print(f"Limiar de energia: {cls.ENERGY_THRESHOLD}")
        print(f"Limiar de pausa: {cls.PAUSE_THRESHOLD}")
        print("=" * 30)

# Instância global de configuração
config = Config()

if __name__ == "__main__":
    config.print_config()
