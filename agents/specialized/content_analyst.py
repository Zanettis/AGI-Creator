"""
Agente Content Analyst especializado.
Centraliza toda a lógica específica deste agente.
"""
from typing import Optional
from agents.base import AgentBuilder
from agents.models import StyleBlueprint
from tools.file_tools import list_creator_folders, read_creator_content, list_available_creators

def create_content_analyst_agent(session_id: Optional[str] = None, structured_output: bool = True):
    """
    Factory para criar o agente Content Analyst.
    
    Args:
        session_id: ID da sessão para persistência de histórico
        structured_output: Se True, usa StyleBlueprint como response_model
    
    Returns:
        Agent configurado como Content Analyst
    """
    base_instructions = [
        "Você analisa transcrições e métricas de vídeos para entender POR QUE eles deram certo.",
        "Identifique o Hook (gancho), a Retenção, o Call to Action e o Estilo de Script.",
        "Sua análise deve ser técnica e orientada a dados, extraindo 'blueprints' que podem ser replicados."
    ]
    
    # Instruções para usar as ferramentas
    tool_instructions = [
        "",
        "## Ferramentas Disponíveis:",
        "1. Use 'list_available_creators' para ver quais criadores estão disponíveis.",
        "2. Use 'read_creator_content' para ler as transcrições de um criador específico.",
        "3. Após ler o conteúdo, faça uma análise profunda focada em:",
        "   - hook_patterns: Padrões de hooks identificados",
        "   - tone: Tom de voz predominante",
        "   - structure: Estrutura narrativa típica",
        "   - key_phrases: Frases ou expressões recorrentes",
        "   - pacing: Ritmo de fala estimado",
        "   - content_themes: Temas ou tópicos recorrentes",
        "   - engagement_tactics: Táticas de engajamento usadas"
    ]
    
    builder = (
        AgentBuilder("content_analyst")
        .with_model()
        .with_database()
        .with_tools([list_available_creators, list_creator_folders, read_creator_content])
        .with_description("Você é um analista de conteúdo viral especializado em decifrar padrões de sucesso.")
        .with_instructions(base_instructions + tool_instructions)
        .with_session(session_id)
    )
    
    # Adiciona structured output se solicitado
    if structured_output:
        builder.with_response_model(StyleBlueprint)
        builder.with_instructions([
            "IMPORTANTE: Retorne sua análise no formato estruturado StyleBlueprint com TODOS os campos preenchidos."
        ])
    
    return builder.build()
