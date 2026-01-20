"""
Classe base e helpers para criação de agentes.
Centraliza lógica comum e reduz duplicação.
"""
from typing import Optional, List, Any
from agno.agent import Agent
from agno.models.groq import Groq
from agents.config import AgentConfig
from agents.storage import get_db
from agents.knowledge import knowledge_base

class AgentBuilder:
    """
    Builder pattern para criação de agentes com configurações padrão.
    Reduz duplicação e facilita mudanças globais.
    """
    
    def __init__(self, name: str):
        self.name = name
        self._model = None
        self._db = None
        self._knowledge = None
        self._tools = []
        self._instructions = []
        self._description = ""
        self._session_id = None
        self._response_model = None
        self._add_history = True
        self._add_knowledge = True
        self._search_knowledge = False
        self._num_history_runs = AgentConfig.DEFAULT_NUM_HISTORY_RUNS
        self._markdown = AgentConfig.DEFAULT_MARKDOWN
    
    def with_model(self, model_id: str = None):
        """Define o modelo LLM."""
        model_id = model_id or AgentConfig.DEFAULT_MODEL_ID
        self._model = Groq(id=model_id)
        return self
    
    def with_database(self, db=None):
        """Define o banco de dados."""
        self._db = db or get_db()
        return self
    
    def with_knowledge(self, knowledge=None, add_to_context=True, search=False):
        """Define a base de conhecimento."""
        self._knowledge = knowledge or knowledge_base
        self._add_knowledge = add_to_context
        self._search_knowledge = search
        return self
    
    def with_tools(self, tools: List[Any]):
        """Adiciona ferramentas ao agente."""
        self._tools.extend(tools)
        return self
    
    def with_instructions(self, instructions):
        """Define instruções (string ou lista)."""
        if isinstance(instructions, str):
            self._instructions = [instructions]
        else:
            self._instructions = instructions
        return self
    
    def with_instructions_from_file(self, agent_name: str, fallback: str = ""):
        """Carrega instruções de arquivo."""
        prompt = AgentConfig.load_prompt(agent_name, fallback)
        return self.with_instructions(prompt)
    
    def with_description(self, description: str):
        """Define a descrição do agente."""
        self._description = description
        return self
    
    def with_session(self, session_id: Optional[str]):
        """Define o session_id."""
        self._session_id = session_id
        return self
    
    def with_response_model(self, model):
        """Define o Pydantic model para structured output."""
        self._response_model = model
        return self
    
    def with_history(self, enabled=True, num_runs=None):
        """Configura histórico de conversas."""
        self._add_history = enabled
        if num_runs is not None:
            self._num_history_runs = num_runs
        return self
    
    def build(self) -> Agent:
        """Constrói o agente com as configurações definidas."""
        # Defaults
        if self._model is None:
            self.with_model()
        if self._db is None:
            self.with_database()
        
        agent_config = {
            "name": self.name,
            "model": self._model,
            "db": self._db,
            "description": self._description,
            "instructions": self._instructions,
            "tools": self._tools,
            "session_id": self._session_id,
            "markdown": self._markdown,
            "add_history_to_context": self._add_history,
            "num_history_runs": self._num_history_runs,
        }
        
        # Optional configs
        if self._knowledge:
            agent_config["knowledge"] = self._knowledge
            agent_config["add_knowledge_to_context"] = self._add_knowledge
            agent_config["search_knowledge"] = self._search_knowledge
        
        if self._response_model:
            agent_config["response_model"] = self._response_model
        
        return Agent(**agent_config)


def get_default_model():
    """Retorna o modelo LLM padrão."""
    return Groq(id=AgentConfig.DEFAULT_MODEL_ID)
