"""
Agente Copywriter especializado.
Centraliza toda a lógica específica deste agente.
"""
from typing import Optional
from agno.tools.tavily import TavilyTools
from agents.base import AgentBuilder
from agents.config import AgentConfig

def create_copywriter_agent(session_id: Optional[str] = None):
    """
    Factory para criar o agente Copywriter.
    
    Args:
        session_id: ID da sessão para persistência de histórico
    
    Returns:
        Agent configurado como Copywriter
    """
    return (
        AgentBuilder("copywriter")
        .with_model()
        .with_database()
        .with_knowledge(add_to_context=True, search=False)
        .with_tools([TavilyTools()])
        .with_description("Você é um copywriter especialista em marketing direto.")
        .with_instructions_from_file(
            "copywriter",
            fallback="Escreva copies persuasivas."
        )
        .with_session(session_id)
        .with_history(enabled=True, num_runs=3)
        .build()
    )
