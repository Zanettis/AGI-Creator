"""
Configurações centralizadas para agentes.
Carrega variáveis de ambiente e define defaults.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class AgentConfig:
    """Configuração global para agentes."""
    
    # Database
    DATABASE_URL = os.getenv("DATABASE_URL")
    
    # LLM
    DEFAULT_MODEL_ID = os.getenv("DEFAULT_MODEL_ID", "llama-3.3-70b-versatile")
    DEFAULT_MODEL_PROVIDER = os.getenv("DEFAULT_MODEL_PROVIDER", "groq")
    
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # Embeddings
    EMBEDDER_TYPE = os.getenv("EMBEDDER_TYPE", "fastembed")
    EMBEDDER_MODEL = os.getenv("EMBEDDER_MODEL", "BAAI/bge-small-en-v1.5")
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent
    PROMPTS_DIR = BASE_DIR / "prompts"
    CONFIGS_DIR = BASE_DIR / "configs"
    VIDEOS_DIR = BASE_DIR / "Videos"
    
    # Agent Defaults
    DEFAULT_NUM_HISTORY_RUNS = 3
    DEFAULT_MARKDOWN = True
    
    @classmethod
    def get_prompt_path(cls, agent_name: str) -> Path:
        """Retorna o caminho do arquivo de prompt para um agente."""
        return cls.PROMPTS_DIR / f"{agent_name}.md"
    
    @classmethod
    def load_prompt(cls, agent_name: str, fallback: str = "") -> str:
        """Carrega o prompt de um agente ou retorna fallback."""
        prompt_path = cls.get_prompt_path(agent_name)
        if prompt_path.exists():
            return prompt_path.read_text(encoding="utf-8")
        return fallback
