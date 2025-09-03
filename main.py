#!/usr/bin/env python3
'''
Analizador de pastas e arquivos. Ele o verifica o tamanho e a quantidade dos arquivos.
'''

from controllers.file_analyzer_controller import FileAnalyzerController

def main():
    """Função principal"""
    app = FileAnalyzerController()
    app.run()

if __name__ == "__main__":
    main()
