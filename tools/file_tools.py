"""
Ferramentas para leitura de arquivos locais.
Reutilizáveis entre diferentes agentes.
"""
from pathlib import Path
from typing import List
from agents.config import AgentConfig

def list_creator_folders() -> List[str]:
    """
    Lista pastas dentro do diretório Videos.
    
    Returns:
        Lista de nomes de pastas ou mensagem de erro.
    """
    videos_dir = AgentConfig.VIDEOS_DIR
    if not videos_dir.exists():
        return []
    
    folders = [f.name for f in videos_dir.iterdir() if f.is_dir()]
    return folders


def read_creator_content(creator_name: str) -> str:
    """
    Lê conteúdo JSON processado de um criador específico.
    
    Args:
        creator_name: Nome do criador (arquivo .json na raiz)
    
    Returns:
        Conteúdo do arquivo JSON ou mensagem de erro.
    """
    json_path = AgentConfig.BASE_DIR / f"{creator_name}.json"
    
    if not json_path.exists():
        return f"❌ Conteúdo processado para '{creator_name}' não encontrado. Verifique se o transcripter.py foi executado."
    
    try:
        return json_path.read_text(encoding="utf-8")
    except Exception as e:
        return f"❌ Erro ao ler arquivo {creator_name}.json: {str(e)}"


def list_available_creators() -> str:
    """
    Lista todos os criadores disponíveis (arquivos .json na raiz).
    
    Returns:
        String formatada com lista de criadores.
    """
    base_dir = AgentConfig.BASE_DIR
    json_files = list(base_dir.glob("*.json"))
    
    if not json_files:
        return "Nenhum criador disponível. Execute transcripter.py primeiro."
    
    creators = [f.stem for f in json_files]
    return "Criadores disponíveis:\n" + "\n".join(f"- {c}" for c in creators)
