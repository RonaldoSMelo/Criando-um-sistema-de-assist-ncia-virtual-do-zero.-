# INSTRUÇÕES DE INSTALAÇÃO E USO

## 🚀 Instalação Rápida

### Windows
1. Execute o arquivo `install.bat` clicando duas vezes nele
2. Aguarde a instalação das dependências
3. Execute `python main.py` para iniciar o sistema

### Linux/Mac
1. Abra o terminal na pasta do projeto
2. Execute: `chmod +x install.sh && ./install.sh`
3. Execute: `python3 main.py` para iniciar o sistema

## 📋 Pré-requisitos

- Python 3.7 ou superior
- Microfone funcional
- Alto-falantes ou fones de ouvido
- Conexão com internet (para reconhecimento de fala e Wikipedia)

## 🔧 Instalação Manual

1. **Clone ou baixe o projeto**
2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verifique a instalação:**
   ```bash
   python test_system.py
   ```

## 🎯 Como Usar

### 1. Executar o Sistema Completo
```bash
python main.py
```
- Escolha a opção 1 para modo de voz
- Diga "assistente" para ativar
- Use comandos de voz para interagir

### 2. Testar Módulos Individuais
```bash
# Text-to-Speech
python modules/tts_module.py

# Speech-to-Text  
python modules/stt_module.py

# Assistente Virtual
python modules/virtual_assistant.py
```

### 3. Ver Exemplos de Uso
```bash
python exemplos_uso.py
```

## 🗣️ Comandos de Voz Disponíveis

| Comando | Ação |
|---------|------|
| "Que horas são" | Mostra a hora atual |
| "Qual é a data de hoje" | Mostra a data atual |
| "Pesquisar [termo] no Wikipedia" | Busca na Wikipedia |
| "Abrir YouTube" | Abre o YouTube no navegador |
| "Onde fica a farmácia mais próxima" | Busca farmácias próximas |
| "Como está o clima" | Informações do clima |
| "Sair" ou "Encerrar" | Para o assistente |

## ⚙️ Configurações

### Arquivo de Configuração
Edite `env_example.txt` e renomeie para `.env`:

```bash
# Configurações de Áudio
VOICE_RATE=150          # Velocidade da fala
VOICE_VOLUME=0.9        # Volume (0.0 a 1.0)

# Configurações de Reconhecimento
LANGUAGE=pt-BR          # Idioma
ENERGY_THRESHOLD=4000   # Sensibilidade do microfone
PAUSE_THRESHOLD=0.8     # Pausa para fim da fala
```

### Configurações Avançadas
Edite `config.py` para personalizações avançadas.

## 🧪 Testando o Sistema

### Teste Básico
```bash
python test_system.py
```

### Teste de Funcionalidades
```bash
python main.py
# Escolha opção 4 para testar módulo Helpers
# Escolha opção 5 para modo demonstração
```

## 🔍 Solução de Problemas

### Erro de Microfone
- Verifique se o microfone está conectado e funcionando
- Teste em outros aplicativos
- Verifique permissões do sistema

### Erro de Áudio
- Verifique se os alto-falantes estão funcionando
- Teste o volume do sistema
- Verifique drivers de áudio

### Erro de Dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Erro de Reconhecimento de Fala
- Verifique conexão com internet
- Fale claramente e em volume adequado
- Ajuste `ENERGY_THRESHOLD` no arquivo de configuração

## 📱 Funcionalidades Avançadas

### Adicionar Novos Comandos
Edite `utils/helpers.py` e adicione novas funções na função `process_command()`.

### Personalizar Voz
```python
from modules.tts_module import TTSModule

tts = TTSModule()
tts.change_voice_rate(120)  # Mais lento
tts.change_volume(0.7)      # Mais baixo
```

### Configurar Idioma
```python
from modules.stt_module import STTModule

stt = STTModule()
stt.change_language('en-US')  # Inglês
```

## 🌟 Dicas de Uso

1. **Fale claramente** e em volume adequado
2. **Use comandos simples** e diretos
3. **Aguarde a resposta** antes de dar novo comando
4. **Teste em ambiente silencioso** para melhor reconhecimento
5. **Use o modo interativo** para testar comandos

## 📚 Recursos Adicionais

- **Documentação completa**: `README.md`
- **Exemplos práticos**: `exemplos_uso.py`
- **Configurações**: `config.py`
- **Testes**: `test_system.py`

## 🆘 Suporte

Se encontrar problemas:
1. Execute `python test_system.py` para diagnóstico
2. Verifique as mensagens de erro no terminal
3. Consulte a documentação em `README.md`
4. Teste módulos individuais para isolar problemas

## 🎉 Pronto!

Seu sistema de assistência virtual está funcionando! Experimente diferentes comandos e divirta-se com a tecnologia de PLN!
