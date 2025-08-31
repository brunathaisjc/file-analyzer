#!/usr/bin/env python3
"""
Analisador de Arquivos - MVC
Autor: Seu Nome
Descrição: Analisa pastas e retorna quantidade e tamanho dos arquivos
"""

from controllers.file_analyzer_controller import FileAnalyzerController

def main():
    """Função principal"""
    app = FileAnalyzerController()
    app.run()

if __name__ == "__main__":
    main()