"""
Utilitários e funções auxiliares para o sistema de assistência virtual
"""

import webbrowser
import datetime
import wikipedia
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import requests
import json

def get_current_time():
    """Retorna a hora atual formatada"""
    now = datetime.datetime.now()
    return now.strftime("%H:%M")

def get_current_date():
    """Retorna a data atual formatada"""
    now = datetime.datetime.now()
    return now.strftime("%d/%m/%Y")

def search_wikipedia(query):
    """Pesquisa um termo na Wikipedia"""
    try:
        # Configurar idioma português
        wikipedia.set_lang('pt')
        
        # Buscar resumo
        summary = wikipedia.summary(query, sentences=3)
        return summary
    except Exception as e:
        return f"Desculpe, não consegui encontrar informações sobre '{query}' na Wikipedia."

def open_youtube():
    """Abre o YouTube no navegador"""
    try:
        webbrowser.open("https://www.youtube.com")
        return "YouTube aberto no navegador"
    except Exception as e:
        return "Erro ao abrir o YouTube"

def find_nearest_pharmacy(location="São Paulo, Brasil"):
    """Encontra farmácias próximas usando OpenStreetMap"""
    try:
        geolocator = Nominatim(user_agent="assistente_virtual")
        
        # Geocodificar a localização
        location_coords = geolocator.geocode(location)
        
        if location_coords:
            # Buscar farmácias próximas (simulação)
            # Em um sistema real, você usaria APIs como Google Places ou OpenStreetMap
            return f"Farmácias próximas encontradas em {location}. Use aplicativos como Google Maps para localização precisa."
        else:
            return "Não consegui determinar sua localização. Tente especificar uma cidade."
            
    except Exception as e:
        return "Erro ao buscar farmácias próximas"

def get_weather(city="São Paulo"):
    """Obtém informações do clima (simulação)"""
    # Em um sistema real, você usaria uma API de clima como OpenWeatherMap
    return f"Informações do clima para {city} não disponíveis no momento. Use aplicativos especializados para dados precisos."

def process_command(command):
    """Processa comandos de voz e retorna respostas apropriadas"""
    command = command.lower()
    
    if "hora" in command or "horas" in command:
        return f"São {get_current_time()}"
    
    elif "data" in command or "dia" in command:
        return f"Hoje é {get_current_date()}"
    
    elif "youtube" in command or "abrir youtube" in command:
        return open_youtube()
    
    elif "wikipedia" in command or "pesquisar" in command:
        # Extrair o termo de pesquisa
        if "pesquisar" in command:
            query = command.replace("pesquisar", "").replace("no wikipedia", "").strip()
            if query:
                return search_wikipedia(query)
        return "Por favor, especifique o que deseja pesquisar na Wikipedia"
    
    elif "farmácia" in command or "farmacia" in command:
        return find_nearest_pharmacy()
    
    elif "clima" in command or "tempo" in command:
        return get_weather()
    
    elif "sair" in command or "encerrar" in command or "parar" in command:
        return "Encerrando o assistente virtual. Até logo!"
    
    else:
        return "Desculpe, não entendi esse comando. Pode repetir?"
