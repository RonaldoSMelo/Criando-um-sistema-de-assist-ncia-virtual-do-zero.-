#!/usr/bin/env python3
"""
Script para configurar e subir o projeto para o GitHub
"""

import os
import subprocess
import sys
import getpass

def run_command(command, description):
    """Executa um comando e trata erros"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} concluído com sucesso!")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao {description.lower()}: {e}")
        print(f"Stderr: {e.stderr}")
        return None

def check_git_status():
    """Verifica o status do Git"""
    print("🔍 Verificando status do Git...")
    
    # Verificar se é um repositório Git
    if not os.path.exists('.git'):
        print("❌ Diretório não é um repositório Git!")
        return False
    
    # Verificar status
    status = run_command("git status", "Verificando status do Git")
    if status is None:
        return False
    
    return True

def setup_git_config():
    """Configura o Git se necessário"""
    print("\n⚙️ Configurando Git...")
    
    # Verificar configuração atual
    user_name = run_command("git config user.name", "Obtendo nome do usuário")
    user_email = run_command("git config user.email", "Obtendo email do usuário")
    
    if not user_name or not user_email:
        print("\n📝 Configuração do Git necessária:")
        
        if not user_name:
            name = input("Digite seu nome: ").strip()
            if name:
                run_command(f'git config user.name "{name}"', "Configurando nome do usuário")
        
        if not user_email:
            email = input("Digite seu email: ").strip()
            if email:
                run_command(f'git config user.email "{email}"', "Configurando email do usuário")

def add_files_to_git():
    """Adiciona arquivos ao Git"""
    print("\n📁 Adicionando arquivos ao Git...")
    
    # Adicionar todos os arquivos
    run_command("git add .", "Adicionando arquivos")
    
    # Verificar o que será commitado
    status = run_command("git status --porcelain", "Verificando arquivos para commit")
    if status:
        print("\n📋 Arquivos que serão commitados:")
        print(status)
    else:
        print("📋 Nenhum arquivo para commitar")

def create_initial_commit():
    """Cria o commit inicial"""
    print("\n💾 Criando commit inicial...")
    
    # Verificar se já existe commit
    commits = run_command("git log --oneline", "Verificando commits existentes")
    
    if commits and len(commits.strip().split('\n')) > 0:
        print("✅ Repositório já possui commits")
        return True
    
    # Criar commit inicial
    commit_message = "feat: implementação inicial do sistema de assistência virtual"
    result = run_command(f'git commit -m "{commit_message}"', "Criando commit inicial")
    
    return result is not None

def setup_remote_repository():
    """Configura o repositório remoto"""
    print("\n🌐 Configurando repositório remoto...")
    
    # Verificar se já existe remote
    remotes = run_command("git remote -v", "Verificando repositórios remotos")
    
    if remotes and "origin" in remotes:
        print("✅ Repositório remoto já configurado")
        return True
    
    # Solicitar URL do repositório
    print("\n📝 Para configurar o repositório remoto, você precisa:")
    print("1. Criar um repositório no GitHub")
    print("2. Copiar a URL do repositório")
    
    repo_url = input("\nDigite a URL do repositório (ex: https://github.com/usuario/repo.git): ").strip()
    
    if repo_url:
        result = run_command(f'git remote add origin "{repo_url}"', "Adicionando repositório remoto")
        return result is not None
    else:
        print("❌ URL não fornecida. Configure manualmente com:")
        print("git remote add origin <URL_DO_REPOSITORIO>")
        return False

def push_to_github():
    """Faz push para o GitHub"""
    print("\n🚀 Fazendo push para o GitHub...")
    
    # Verificar se existe branch main
    branches = run_command("git branch", "Verificando branches")
    
    if "main" not in branches:
        # Renomear master para main se necessário
        if "master" in branches:
            run_command("git branch -M main", "Renomeando branch master para main")
        else:
            run_command("git checkout -b main", "Criando branch main")
    
    # Fazer push
    result = run_command("git push -u origin main", "Fazendo push para o GitHub")
    
    return result is not None

def show_next_steps():
    """Mostra os próximos passos"""
    print("\n" + "="*60)
    print("🎉 CONFIGURAÇÃO CONCLUÍDA!")
    print("="*60)
    
    print("\n📋 Próximos passos:")
    print("1. ✅ Repositório Git configurado")
    print("2. ✅ Arquivos adicionados ao Git")
    print("3. ✅ Commit inicial criado")
    print("4. ✅ Repositório remoto configurado")
    print("5. ✅ Push para o GitHub realizado")
    
    print("\n🔗 Seu projeto está disponível no GitHub!")
    print("🌐 Acesse: https://github.com/[seu-usuario]/[seu-repositorio]")
    
    print("\n📚 Recursos disponíveis:")
    print("- README.md: Documentação principal")
    print("- INSTRUCOES.md: Guia de instalação e uso")
    print("- CONTRIBUTING.md: Como contribuir")
    print("- exemplos_uso.py: Exemplos práticos")
    
    print("\n🚀 Para continuar desenvolvendo:")
    print("git add .")
    print("git commit -m 'feat: nova funcionalidade'")
    print("git push origin main")

def main():
    """Função principal"""
    print("🚀 CONFIGURADOR DO GITHUB - SISTEMA DE ASSISTÊNCIA VIRTUAL")
    print("=" * 70)
    
    # Verificar se Git está instalado
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git não está instalado!")
        print("📥 Instale o Git em: https://git-scm.com/")
        return
    
    # Verificar status do Git
    if not check_git_status():
        print("❌ Não foi possível verificar o status do Git")
        return
    
    # Configurar Git
    setup_git_config()
    
    # Adicionar arquivos
    add_files_to_git()
    
    # Criar commit inicial
    if not create_initial_commit():
        print("❌ Falha ao criar commit inicial")
        return
    
    # Configurar repositório remoto
    if not setup_remote_repository():
        print("❌ Falha ao configurar repositório remoto")
        return
    
    # Fazer push
    if not push_to_github():
        print("❌ Falha ao fazer push para o GitHub")
        return
    
    # Mostrar próximos passos
    show_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operação cancelada pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        print("🔧 Tente executar os comandos manualmente:")
        print("git add .")
        print("git commit -m 'feat: implementação inicial'")
        print("git remote add origin <URL_DO_REPOSITORIO>")
        print("git push -u origin main")
