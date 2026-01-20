"""
Pydantic models for structured data in AGI-Creator.
Defines schemas for Style Blueprints and other structured outputs.
"""
from pydantic import BaseModel, Field
from typing import List, Optional

class StyleBlueprint(BaseModel):
    """
    Structured representation of a creator's content style.
    Used by the Analysis Agent to return consistent, parseable data.
    """
    creator_name: str = Field(..., description="Nome do criador analisado")
    
    hook_patterns: List[str] = Field(
        default_factory=list,
        description="Padrões de hooks identificados (ex: 'Pergunta provocativa', 'Estatística chocante')"
    )
    
    tone: str = Field(..., description="Tom de voz predominante (ex: 'Casual e amigável', 'Técnico e autoritário')")
    
    structure: str = Field(
        ..., 
        description="Estrutura narrativa típica (ex: 'Hook → Problema → Solução → CTA')"
    )
    
    key_phrases: List[str] = Field(
        default_factory=list,
        description="Frases ou expressões recorrentes que definem o estilo"
    )
    
    pacing: Optional[str] = Field(
        None,
        description="Ritmo de fala estimado (ex: 'Rápido e dinâmico', 'Pausado e reflexivo')"
    )
    
    content_themes: List[str] = Field(
        default_factory=list,
        description="Temas ou tópicos recorrentes no conteúdo"
    )
    
    engagement_tactics: List[str] = Field(
        default_factory=list,
        description="Táticas de engajamento usadas (ex: 'Perguntas diretas', 'Storytelling pessoal')"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "creator_name": "Jeff Nippard",
                "hook_patterns": [
                    "Pergunta sobre mito fitness",
                    "Estatística surpreendente de estudo"
                ],
                "tone": "Técnico mas acessível, baseado em evidências",
                "structure": "Hook científico → Explicação técnica → Aplicação prática → Resumo",
                "key_phrases": [
                    "Studies show that...",
                    "The science says...",
                    "Here's what you need to know"
                ],
                "pacing": "Moderado, com pausas para ênfase em dados",
                "content_themes": ["Hipertrofia", "Nutrição baseada em evidências", "Técnica de exercícios"],
                "engagement_tactics": ["Referências a estudos", "Demonstrações visuais", "Desmistificação de broscience"]
            }
        }
