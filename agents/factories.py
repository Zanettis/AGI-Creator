"""
Factory central para criação de agentes.
Ponto único de acesso para instanciar agentes no sistema.
"""
from typing import Optional
from agno.agent import Agent
from agents.specialized.copywriter import create_copywriter_agent
from agents.specialized.trend_discovery import create_trend_discovery_agent
from agents.specialized.content_analyst import create_content_analyst_agent
from agents.specialized.general_assistant import create_assistant_agent

# Exports principais
__all__ = [
    "get_copywriter_agent",
    "get_trend_agent",
    "get_analysis_agent",
    "get_enhanced_analysis_agent",
    "get_assistant_agent"
]

def get_copywriter_agent(session_id: Optional[str] = None) -> Agent:
    """
    Factory para obter o agente Copywriter.
    
    Args:
        session_id: ID da sessão para persistência
    
    Returns:
        Agent configurado como Copywriter
    """
    return create_copywriter_agent(session_id)


def get_trend_agent(session_id: Optional[str] = None) -> Agent:
    """
    Factory para obter o agente Trend Discovery.
    
    Args:
        session_id: ID da sessão para persistência
    
    Returns:
        Agent configurado como Trend Discovery
    """
    return create_trend_discovery_agent(session_id)


def get_analysis_agent(session_id: Optional[str] = None) -> Agent:
    """
    Factory para obter o agente Content Analyst (sem structured output).
    
    Args:
        session_id: ID da sessão para persistência
    
    Returns:
        Agent configurado como Content Analyst
    """
    return create_content_analyst_agent(session_id, structured_output=False)


def get_enhanced_analysis_agent(session_id: Optional[str] = None) -> Agent:
    """
    Factory para obter o agente Content Analyst com structured output (StyleBlueprint).
    
    Args:
        session_id: ID da sessão para persistência
    
    Returns:
        Agent configurado como Content Analyst com Pydantic response model
    """
    return create_content_analyst_agent(session_id, structured_output=True)


def get_assistant_agent(session_id: Optional[str] = None) -> Agent:
    """
    Factory para obter o agente Assistente Geral.
    
    Args:
        session_id: ID da sessão
    
    Returns:
        Agent configurado como Assistente
    """
    return create_assistant_agent(session_id)
