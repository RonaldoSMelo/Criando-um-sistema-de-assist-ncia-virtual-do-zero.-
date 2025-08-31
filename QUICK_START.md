# 🚀 INÍCIO RÁPIDO - Sistema de Assistência Virtual

## ⚡ Instalação em 3 Passos

### 1. Clone o Projeto
```bash
git clone https://github.com/SEU_USUARIO/sistema-assistencia-virtual.git
cd sistema-assistencia-virtual
```

### 2. Instale as Dependências
```bash
# Windows
install.bat

# Linux/Mac
chmod +x install.sh && ./install.sh
```

### 3. Execute o Sistema
```bash
python main.py
```

## 🎯 Funcionalidades Principais

- 🗣️ **Text-to-Speech**: Converte texto em fala
- 👂 **Speech-to-Text**: Reconhece comandos de voz
- 🤖 **Assistente Virtual**: Executa comandos automatizados
- 🌐 **Integrações**: Wikipedia, YouTube, geolocalização

## 🗣️ Comandos de Voz

| Comando | Ação |
|---------|------|
| "Que horas são" | Mostra hora atual |
| "Abrir YouTube" | Abre YouTube |
| "Pesquisar [termo] no Wikipedia" | Busca na Wikipedia |
| "Onde fica a farmácia mais próxima" | Localiza farmácias |
| "Sair" | Para o assistente |

## 🔧 Testes Rápidos

```bash
# Teste básico
python test_system.py

# Teste TTS
python modules/tts_module.py

# Teste STT
python modules/stt_module.py

# Exemplos práticos
python exemplos_uso.py
```

## 📚 Documentação Completa

- 📖 **README.md**: Visão geral
- 📋 **INSTRUCOES.md**: Guia completo
- 🚀 **GITHUB_SETUP.md**: Como subir para GitHub
- 🤝 **CONTRIBUTING.md**: Como contribuir

## 🆘 Problemas Comuns

### Microfone não funciona
- Verifique permissões do sistema
- Teste em outros aplicativos
- Ajuste `ENERGY_THRESHOLD` em `config.py`

### Erro de dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Voz não funciona
- Verifique volume do sistema
- Teste drivers de áudio
- Ajuste configurações em `config.py`

## 🌟 Dicas de Uso

1. **Fale claramente** e em volume adequado
2. **Use comandos simples** e diretos
3. **Aguarde a resposta** antes de dar novo comando
4. **Teste em ambiente silencioso**
5. **Use o modo interativo** para testes

## 🚀 Próximos Passos

1. ✅ **Instalar e testar** o sistema
2. 🎯 **Personalizar** comandos e funcionalidades
3. 🌐 **Subir para GitHub** usando `setup_github.py`
4. 🤝 **Contribuir** com melhorias
5. 📚 **Documentar** novas funcionalidades

---

**🎉 Seu Sistema de Assistência Virtual está funcionando! Divirta-se com a tecnologia de PLN! 🚀**
