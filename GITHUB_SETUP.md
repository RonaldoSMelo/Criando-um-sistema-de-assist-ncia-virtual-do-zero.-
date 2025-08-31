# 🚀 Guia para Subir o Projeto para o GitHub

Este guia te ajudará a subir o Sistema de Assistência Virtual para o GitHub de forma simples e rápida!

## 📋 Pré-requisitos

- ✅ Git instalado no seu computador
- ✅ Conta no GitHub
- ✅ Projeto funcionando localmente

## 🎯 Opção 1: Automático (Recomendado)

### 1. Execute o script automático:
```bash
python setup_github.py
```

O script irá:
- ✅ Verificar configuração do Git
- ✅ Configurar usuário e email se necessário
- ✅ Adicionar todos os arquivos
- ✅ Criar commit inicial
- ✅ Configurar repositório remoto
- ✅ Fazer push para o GitHub

## 🔧 Opção 2: Manual

### 1. Criar Repositório no GitHub

1. Acesse [github.com](https://github.com) e faça login
2. Clique no botão **"New"** ou **"+"** → **"New repository"**
3. Configure o repositório:
   - **Repository name**: `sistema-assistencia-virtual`
   - **Description**: `Sistema de Assistência Virtual com PLN em Python`
   - **Visibility**: Escolha entre Public ou Private
   - **NÃO** marque "Add a README file" (já temos um)
   - **NÃO** marque "Add .gitignore" (já temos um)
4. Clique em **"Create repository"**

### 2. Configurar Git Local

```bash
# Verificar configuração atual
git config user.name
git config user.email

# Configurar se necessário
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
```

### 3. Adicionar Arquivos ao Git

```bash
# Adicionar todos os arquivos
git add .

# Verificar o que será commitado
git status
```

### 4. Criar Commit Inicial

```bash
git commit -m "feat: implementação inicial do sistema de assistência virtual"
```

### 5. Configurar Repositório Remoto

```bash
# Substitua pela URL do seu repositório
git remote add origin https://github.com/SEU_USUARIO/sistema-assistencia-virtual.git

# Verificar se foi configurado
git remote -v
```

### 6. Fazer Push para o GitHub

```bash
# Renomear branch para main (padrão atual)
git branch -M main

# Fazer push
git push -u origin main
```

## 🔍 Verificação

Após o push, você deve ver:
- ✅ Todos os arquivos no GitHub
- ✅ README.md renderizado
- ✅ Badges e documentação visíveis
- ✅ Estrutura de pastas organizada

## 📁 Estrutura que será enviada para o GitHub

```
📁 sistema-assistencia-virtual/
├── 📄 README.md                    # Documentação principal
├── 📄 INSTRUCOES.md                # Guia de instalação
├── 📄 GITHUB_SETUP.md              # Este arquivo
├── 📄 CONTRIBUTING.md              # Guia de contribuição
├── 📄 LICENSE                      # Licença MIT
├── 📄 requirements.txt             # Dependências Python
├── 📄 main.py                      # Arquivo principal
├── 📄 config.py                    # Configurações
├── 📄 test_system.py               # Testes do sistema
├── 📄 exemplos_uso.py              # Exemplos práticos
├── 📄 setup_github.py              # Script de configuração
├── 📄 install.bat                  # Instalador Windows
├── 📄 install.sh                   # Instalador Linux/Mac
├── 📄 env_example.txt              # Configurações de ambiente
├── 📁 .github/                     # Templates e workflows
│   ├── 📁 ISSUE_TEMPLATE/          # Templates de issues
│   └── 📁 workflows/               # GitHub Actions
├── 📁 modules/                     # Módulos do sistema
│   ├── 📄 tts_module.py           # Text-to-Speech
│   ├── 📄 stt_module.py           # Speech-to-Text
│   └── 📄 virtual_assistant.py    # Assistente principal
└── 📁 utils/                       # Utilitários
    └── 📄 helpers.py               # Funções auxiliares
```

## 🌟 Recursos do GitHub

### Templates de Issues
- 🐛 **Bug Report**: Para reportar problemas
- 💡 **Feature Request**: Para sugerir melhorias
- ❓ **Question**: Para fazer perguntas

### GitHub Actions
- ✅ **Testes Automatizados**: Executa em Python 3.8-3.11
- 🔍 **Linting**: Verifica qualidade do código
- 📦 **CI/CD**: Integração contínua

### Documentação
- 📚 **README.md**: Visão geral do projeto
- 📖 **Wiki**: Documentação detalhada (pode ser habilitada)
- 🏷️ **Releases**: Versões organizadas

## 🚀 Próximos Passos

### 1. Personalizar o Repositório
- Adicionar descrição detalhada
- Configurar tópicos (topics)
- Adicionar website se aplicável

### 2. Configurar GitHub Pages (Opcional)
```bash
# No GitHub: Settings → Pages
# Source: Deploy from a branch
# Branch: main
# Folder: / (root)
```

### 3. Criar Release
```bash
# No GitHub: Releases → Create a new release
# Tag: v1.0.0
# Title: Sistema de Assistência Virtual v1.0.0
# Description: Primeira versão estável
```

### 4. Configurar Branch Protection (Opcional)
- Settings → Branches
- Add rule para branch `main`
- Require pull request reviews

## 🔧 Comandos Úteis para o Futuro

```bash
# Ver status
git status

# Ver mudanças
git diff

# Adicionar mudanças
git add .

# Fazer commit
git commit -m "feat: nova funcionalidade"

# Fazer push
git push origin main

# Ver histórico
git log --oneline

# Criar nova branch
git checkout -b feature/nova-funcionalidade

# Voltar para main
git checkout main

# Mesclar branch
git merge feature/nova-funcionalidade
```

## 🆘 Solução de Problemas

### Erro: "fatal: remote origin already exists"
```bash
# Remover remote existente
git remote remove origin

# Adicionar novamente
git remote add origin https://github.com/USUARIO/REPO.git
```

### Erro: "fatal: refusing to merge unrelated histories"
```bash
# Forçar merge
git pull origin main --allow-unrelated-histories
```

### Erro: "fatal: The current branch has no upstream branch"
```bash
# Configurar upstream
git push -u origin main
```

### Erro de autenticação
- Use token de acesso pessoal
- Configure credenciais do Git
- Use SSH se preferir

## 🎉 Parabéns!

Seu projeto está no GitHub! Agora você pode:
- ✅ Compartilhar com outros desenvolvedores
- ✅ Receber contribuições da comunidade
- ✅ Manter histórico de mudanças
- ✅ Colaborar em equipe
- ✅ Mostrar seu trabalho no portfólio

## 📞 Suporte

Se encontrar problemas:
1. Verifique os logs de erro
2. Consulte a documentação do Git
3. Abra uma issue no repositório
4. Consulte a comunidade GitHub

---

**🚀 Seu Sistema de Assistência Virtual está pronto para conquistar o mundo! 🌍**
