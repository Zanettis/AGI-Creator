"""
Testes automatizados para o módulo agents.storage
Valida operações CRUD de blueprints e conexão com banco de dados.
"""
import pytest
import os
from dotenv import load_dotenv
from sqlalchemy import text
from agents.storage import (
    get_engine,
    init_blueprint_table,
    save_blueprint,
    list_blueprints,
    get_blueprint_by_id
)

# Load environment variables
load_dotenv()

@pytest.fixture(scope="module")
def setup_database():
    """Fixture para garantir que a tabela de blueprints existe."""
    init_blueprint_table()
    yield
    # Cleanup não é necessário pois usamos o banco de desenvolvimento

def test_database_connection():
    """Testa se a conexão com o banco de dados está funcionando."""
    engine = get_engine()
    assert engine is not None, "Engine do banco de dados não foi criado"
    
    # Testa se consegue executar uma query simples
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1 as test"))
        assert result.first()[0] == 1

def test_init_blueprint_table(setup_database):
    """Testa se a tabela de blueprints é criada corretamente."""
    engine = get_engine()
    with engine.connect() as conn:
        # Verifica se a tabela existe
        result = conn.execute(text("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_schema = 'public' 
                AND table_name = 'style_blueprints'
            )
        """))
        assert result.first()[0] is True, "Tabela style_blueprints não foi criada"

def test_save_and_retrieve_blueprint(setup_database):
    """Testa salvamento e recuperação de um blueprint."""
    # Dados de teste
    test_blueprint = {
        "creator_name": "Test Creator",
        "blueprint_name": "Test Blueprint",
        "description": "Blueprint de teste automatizado",
        "blueprint_json": {
            "analysis": "Este é um teste",
            "hooks": ["Hook 1", "Hook 2"],
            "tone": "Casual"
        }
    }
    
    # Salva o blueprint
    save_blueprint(
        creator_name=test_blueprint["creator_name"],
        blueprint_name=test_blueprint["blueprint_name"],
        description=test_blueprint["description"],
        blueprint_json=test_blueprint["blueprint_json"]
    )
    
    # Lista blueprints e verifica se o teste foi salvo
    blueprints = list_blueprints()
    assert len(blueprints) > 0, "Nenhum blueprint foi retornado"
    
    # Encontra o blueprint de teste
    test_bp = next((b for b in blueprints if b.blueprint_name == "Test Blueprint"), None)
    assert test_bp is not None, "Blueprint de teste não foi encontrado"
    assert test_bp.creator_name == "Test Creator"
    assert test_bp.description == "Blueprint de teste automatizado"

def test_get_blueprint_by_id(setup_database):
    """Testa recuperação de blueprint por ID com JSON completo."""
    # Primeiro lista para pegar um ID válido
    blueprints = list_blueprints()
    assert len(blueprints) > 0, "Nenhum blueprint disponível para teste"
    
    # Pega o primeiro blueprint
    first_bp = blueprints[0]
    
    # Recupera pelo ID
    full_bp = get_blueprint_by_id(str(first_bp.id))
    assert full_bp is not None, "Blueprint não foi recuperado por ID"
    assert full_bp.id == first_bp.id
    assert full_bp.blueprint_name == first_bp.blueprint_name
    assert hasattr(full_bp, 'blueprint_json'), "blueprint_json não está presente"

def test_list_blueprints_order(setup_database):
    """Testa se blueprints são listados em ordem decrescente de criação."""
    blueprints = list_blueprints()
    if len(blueprints) > 1:
        # Verifica se está ordenado por created_at DESC
        for i in range(len(blueprints) - 1):
            assert blueprints[i].created_at >= blueprints[i + 1].created_at, \
                "Blueprints não estão ordenados por data de criação (DESC)"

def test_save_structured_blueprint(setup_database):
    """Testa salvamento de blueprint com estrutura StyleBlueprint."""
    from agents.models import StyleBlueprint
    
    # Create structured blueprint data
    structured_data = {
        "creator_name": "Structured Test Creator",
        "hook_patterns": ["Pattern A", "Pattern B", "Pattern C"],
        "tone": "Technical and authoritative",
        "structure": "Hook → Deep Dive → Practical Application → Summary",
        "key_phrases": ["Research indicates", "Data shows", "Evidence suggests"],
        "pacing": "Moderate with strategic pauses",
        "content_themes": ["Science", "Technology", "Innovation"],
        "engagement_tactics": ["Rhetorical questions", "Case studies", "Visual aids"]
    }
    
    # Save structured blueprint
    save_blueprint(
        creator_name="Structured Test Creator",
        blueprint_name="Structured Test Blueprint",
        description="Testing structured blueprint storage",
        blueprint_json=structured_data
    )
    
    # Retrieve and verify
    blueprints = list_blueprints()
    structured_bp = next((b for b in blueprints if b.blueprint_name == "Structured Test Blueprint"), None)
    
    assert structured_bp is not None, "Structured blueprint not found"
    
    # Get full blueprint with JSON
    full_bp = get_blueprint_by_id(str(structured_bp.id))
    assert full_bp is not None
    
    # Verify structured data is preserved
    bp_json = full_bp.blueprint_json
    if isinstance(bp_json, str):
        import json
        bp_json = json.loads(bp_json)
    
    assert isinstance(bp_json, dict)
    assert 'hook_patterns' in bp_json
    assert len(bp_json['hook_patterns']) == 3
    assert bp_json['tone'] == "Technical and authoritative"
    assert bp_json['structure'] == "Hook → Deep Dive → Practical Application → Summary"
    assert len(bp_json['key_phrases']) == 3
    assert bp_json['pacing'] == "Moderate with strategic pauses"
    assert len(bp_json['content_themes']) == 3
    assert len(bp_json['engagement_tactics']) == 3

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

