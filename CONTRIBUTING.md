# Guia de Contribuição

Obrigado por considerar contribuir com o Sistema de Assistência Virtual com PLN! 

## 🚀 Como Contribuir

### 1. Fork e Clone
1. Faça um fork do repositório
2. Clone o seu fork localmente:
   ```bash
   git clone https://github.com/seu-usuario/sistema-assistencia-virtual.git
   cd sistema-assistencia-virtual
   ```

### 2. Configurar Ambiente
1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute os testes para verificar se tudo está funcionando:
   ```bash
   python test_system.py
   ```

### 3. Criar Branch
Crie uma branch para sua feature:
```bash
git checkout -b feature/nova-funcionalidade
# ou
git checkout -b fix/correcao-bug
```

### 4. Desenvolver
- Implemente suas mudanças
- Adicione testes se aplicável
- Mantenha o código limpo e bem documentado
- Siga as convenções de código existentes

### 5. Testar
Execute os testes para garantir que nada foi quebrado:
```bash
python test_system.py
python main.py  # Teste manual se necessário
```

### 6. Commit e Push
```bash
git add .
git commit -m "feat: adiciona nova funcionalidade X"
git push origin feature/nova-funcionalidade
```

### 7. Pull Request
1. Vá para o seu fork no GitHub
2. Clique em "New Pull Request"
3. Selecione a branch com suas mudanças
4. Descreva o que foi implementado/corrigido
5. Aguarde a revisão

## 📋 Padrões de Commit

Use o padrão [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` Nova funcionalidade
- `fix:` Correção de bug
- `docs:` Documentação
- `style:` Formatação de código
- `refactor:` Refatoração
- `test:` Adição/modificação de testes
- `chore:` Tarefas de manutenção

## 🧪 Testes

### Executar Testes
```bash
# Teste básico do sistema
python test_system.py

# Teste de módulos individuais
python modules/tts_module.py
python modules/stt_module.py
python modules/virtual_assistant.py

# Exemplos de uso
python exemplos_uso.py
```

### Adicionar Novos Testes
Se você adicionar novas funcionalidades, considere adicionar testes correspondentes em `test_system.py`.

## 📚 Documentação

### Atualizar Documentação
- Mantenha o `README.md` atualizado
- Documente novas funcionalidades
- Atualize exemplos de uso se necessário

### Comentários no Código
- Use docstrings para funções e classes
- Comente código complexo
- Mantenha comentários em português

## 🔧 Estrutura do Projeto

```
├── main.py                 # Arquivo principal
├── modules/               # Módulos do sistema
│   ├── tts_module.py     # Text-to-Speech
│   ├── stt_module.py     # Speech-to-Text
│   └── virtual_assistant.py # Assistente principal
├── utils/                 # Utilitários
│   └── helpers.py        # Funções auxiliares
├── requirements.txt       # Dependências
├── README.md             # Documentação principal
├── INSTRUCOES.md         # Instruções detalhadas
└── exemplos_uso.py       # Exemplos práticos
```

## 🐛 Reportar Bugs

### Como Reportar
1. Use o template de issue do GitHub
2. Descreva o problema claramente
3. Inclua passos para reproduzir
4. Adicione informações do sistema (OS, Python version)
5. Inclua logs de erro se disponíveis

### Template de Bug Report
```markdown
## Descrição do Bug
[Descreva o que aconteceu]

## Passos para Reproduzir
1. [Passo 1]
2. [Passo 2]
3. [Passo 3]

## Comportamento Esperado
[Descreva o que deveria acontecer]

## Informações do Sistema
- OS: [ex: Windows 10, Ubuntu 20.04]
- Python: [ex: 3.8.5]
- Versão do projeto: [ex: commit hash]

## Logs de Erro
[Cole aqui qualquer log de erro]
```

## 💡 Sugestões de Melhorias

### Áreas para Contribuição
- **Novos comandos de voz**
- **Melhorias na interface**
- **Suporte a mais idiomas**
- **Integração com APIs externas**
- **Otimizações de performance**
- **Testes automatizados**
- **Documentação**

### Como Sugerir
1. Abra uma issue com a tag `enhancement`
2. Descreva a funcionalidade desejada
3. Explique o benefício para os usuários
4. Discuta com a comunidade

## 🤝 Código de Conduta

- Seja respeitoso e inclusivo
- Mantenha discussões construtivas
- Ajude outros contribuidores
- Reporte comportamento inadequado

## 📞 Suporte

Se você tiver dúvidas sobre como contribuir:
- Abra uma issue no GitHub
- Consulte a documentação existente
- Entre em contato com os mantenedores

## 🎉 Agradecimentos

Obrigado por contribuir para tornar este projeto melhor! Sua ajuda é muito valorizada.

---

**Lembre-se**: Cada contribuição, por menor que seja, faz uma diferença! 🚀
