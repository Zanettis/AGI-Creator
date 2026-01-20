"""
Agente Assistente Geral.
Replicando funcionalidade do antigo agents/assistant.py.
"""
from typing import Optional
from agents.base import AgentBuilder
from agents.knowledge import knowledge_base

def create_assistant_agent(session_id: Optional[str] = None):
    """
    Factory para criar o Agente Assistente Geral.
    
    Args:
        session_id: ID da sessão para persistência de histórico
    
    Returns:
        Agent configurado como Assistente Geral
    """
    instructions = [
        "Você é um assistente útil e conciso.",
        "Responda em português.",
        "Sempre consulte sua base de conhecimento técnica antes de responder.",
        "Se a informação não estiver no contexto, admita que não sabe, mas tente ajudar com base nos princípios gerais de treino do Jeff Nippard se for o caso.",
        "Mantenha o tom profissional e direto."
    ]
    
    return (
        AgentBuilder("Assistant")
        .with_model()
        .with_database()
        .with_knowledge(knowledge=knowledge_base, add_to_context=True, search=False)
        .with_instructions(instructions)
        .with_session(session_id)
        .with_history(enabled=True, num_runs=10)
        .build()
    )
