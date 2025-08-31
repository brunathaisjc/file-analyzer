from typing import List
from models.file_analyzer import FileStats

class CLIView:
    def __init__(self):
        pass
    
    def display_menu(self):
        """Exibe o menu principal"""
        print("\n" + "="*50)
        print("        ANALISADOR DE ARQUIVOS - MVC")
        print("="*50)
    
    def get_directory_path(self) -> str:
        """Solicita o caminho do diretório ao usuário"""
        return input("Digite o caminho da pasta: ").strip()
    
    def display_results(self, directory_path: str, file_count: int, total_size: int, 
                       total_size_formatted: str, files_list: List[FileStats]):
        """Exibe os resultados da análise"""
        print(f"\n{'='*60}")
        print(f"RESULTADOS PARA: {directory_path}")
        print(f"{'='*60}")
        print(f"Quantidade de arquivos: {file_count}")
        print(f"Tamanho total: {total_size_formatted} ({total_size} bytes)")
        print(f"{'='*60}")
        
        if files_list:
            print(f"{'Nome do Arquivo':<30} {'Tamanho':<15}")
            print("-" * 45)
            for file_stats in files_list:
                print(f"{file_stats.name:<30} {file_stats.size_formatted:<15}")
        else:
            print("Nenhum arquivo encontrado nesta pasta.")
        
        print(f"{'='*60}")
    
    def display_error(self, error_message: str):
        """Exibe mensagem de erro"""
        print(f"\n❌ ERRO: {error_message}")
    
    def display_success(self, message: str):
        """Exibe mensagem de sucesso"""
        print(f"\n✅ {message}")
    
    def ask_continue(self) -> bool:
        """Pergunta se o usuário deseja continuar"""
        choice = input("\nDeseja analisar outra pasta? (s/n): ").strip().lower()
        return choice in ['s', 'sim', 'y', 'yes']