#!/usr/bin/env python3
"""
Script para gerar executável do File Analyzer
"""
import os
import subprocess
import sys

def check_pyinstaller():
    """Verifica se PyInstaller está instalado"""
    try:
        import PyInstaller
        print("✅ PyInstaller encontrado!")
        return True
    except ImportError:
        print("❌ PyInstaller não encontrado!")
        return False

def install_pyinstaller():
    """Instala PyInstaller se não estiver presente"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✅ PyInstaller instalado com sucesso!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Falha ao instalar PyInstaller!")
        return False

def build_executable():
    """Gera o executável"""
    print("🔨 Gerando executável...")
    
    # Comando para gerar executável
    cmd = [
        "pyinstaller",
        "--onefile",           # Arquivo único
        "--console",           # Com console (para ver mensagens)
        "--name", "file_analyzer",  # Nome do executável
        "--clean",             # Limpa builds anteriores
        "main.py"
    ]
    
    try:
        subprocess.check_call(cmd)
        print("✅ Executável gerado com sucesso!")
        print("📁 Executável disponível em: dist/file_analyzer" + (".exe" if os.name == 'nt' else ""))
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao gerar executável: {e}")
        return False

def main():
    print("🚀 Iniciando build do File Analyzer...")
    
    # Verifica/instala PyInstaller
    if not check_pyinstaller():
        print("📥 Instalando PyInstaller...")
        if not install_pyinstaller():
            return False
    
    # Gera o executável
    if build_executable():
        print("\n🎉 Build concluído com sucesso!")
        print("💡 Para executar:")
        if os.name == 'nt':  # Windows
            print("   dist\\file_analyzer.exe")
        else:  # Linux/Mac
            print("   ./dist/file_analyzer")
        return True
    else:
        print("\n❌ Falha no build!")
        return False

if __name__ == "__main__":
    main()