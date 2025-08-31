import os
from models.file_analyzer import FileAnalyzerModel
from views.cli_view import CLIView

class FileAnalyzerController:
    def __init__(self):
        self.model = FileAnalyzerModel()
        self.view = CLIView()
    
    def run(self):
        """Executa a aplicação principal"""
        self.view.display_menu()
        
        while True:
            try:
                directory_path = self.view.get_directory_path()
                
                if not directory_path:
                    self.view.display_error("Caminho não pode estar vazio!")
                    continue
                
                # Expande o caminho caso tenha ~ ou variáveis de ambiente
                directory_path = os.path.expanduser(directory_path)
                directory_path = os.path.expandvars(directory_path)
                
                # Analisa o diretório
                file_count, total_size, total_size_formatted, files_list = self.model.get_directory_stats(directory_path)
                
                # Exibe os resultados
                self.view.display_results(directory_path, file_count, total_size, total_size_formatted, files_list)
                
                # Pergunta se deseja continuar
                if not self.view.ask_continue():
                    break
                    
            except FileNotFoundError as e:
                self.view.display_error(str(e))
            except NotADirectoryError as e:
                self.view.display_error(str(e))
            except PermissionError as e:
                self.view.display_error(str(e))
            except KeyboardInterrupt:
                print("\n\n👋 Programa encerrado pelo usuário!")
                break
            except Exception as e:
                self.view.display_error(f"Ocorreu um erro inesperado: {str(e)}")
        
        self.view.display_success("Obrigado por usar o Analisador de Arquivos!")