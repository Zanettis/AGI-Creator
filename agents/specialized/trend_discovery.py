"""
Agente Trend Discovery especializado.
Centraliza toda a lógica específica deste agente.
"""
from typing import Optional
from agno.tools.tavily import TavilyTools
from agents.base import AgentBuilder

def create_trend_discovery_agent(session_id: Optional[str] = None):
    """
    Factory para criar o agente Trend Discovery.
    
    Args:
        session_id: ID da sessão para persistência de histórico
    
    Returns:
        Agent configurado como Trend Discovery
    """
    instructions = [
        "Seu objetivo é encontrar assuntos em alta nas redes sociais e na web.",
        "Use o Tavily para pesquisar em sites específicos como x.com, reddit.com e youtube.com.",
        "Identifique gatilhos de atenção e temas que estão gerando muito engajamento agora.",
        "Apresente um resumo dos temas mais promissores para criação de conteúdo."
    ]
    
    return (
        AgentBuilder("trend_discovery")
        .with_model()
        .with_database()
        .with_tools([TavilyTools()])
        .with_description("Você é um especialista em tendências digitais e análise de hype.")
        .with_instructions_from_file("trend_discovery", fallback=instructions)
        .with_session(session_id)
        .build()
    )
