import os
from typing import Tuple, List
from dataclasses import dataclass

@dataclass
class FileStats:
    name: str
    size: int
    size_formatted: str

class FileAnalyzerModel:
    def __init__(self):
        pass
    
    def get_directory_stats(self, directory_path: str) -> Tuple[int, int, str, List[FileStats]]:
        """
        Retorna estatísticas de uma pasta: quantidade de arquivos, tamanho total e lista de arquivos
        """
        if not os.path.exists(directory_path):
            raise FileNotFoundError(f"Diretório não encontrado: {directory_path}")
        
        if not os.path.isdir(directory_path):
            raise NotADirectoryError(f"O caminho informado não é um diretório: {directory_path}")
        
        total_size = 0
        file_count = 0
        files_list = []
        
        try:
            for filename in os.listdir(directory_path):
                file_path = os.path.join(directory_path, filename)
                if os.path.isfile(file_path):
                    size = os.path.getsize(file_path)
                    total_size += size
                    file_count += 1
                    files_list.append(FileStats(
                        name=filename,
                        size=size,
                        size_formatted=self._format_size(size)
                    ))
        except PermissionError:
            raise PermissionError(f"Permissão negada para acessar o diretório: {directory_path}")
        
        total_size_formatted = self._format_size(total_size)
        
        return file_count, total_size, total_size_formatted, files_list
    
    def _format_size(self, size_bytes: int) -> str:
        """Formata o tamanho em bytes para uma unidade legível"""
        if size_bytes == 0:
            return "0 B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        size = float(size_bytes)
        
        while size >= 1024.0 and i < len(size_names) - 1:
            size /= 1024.0
            i += 1
        
        return f"{size:.2f} {size_names[i]}"