import os
import json
from agno.db.postgres import PostgresDb
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def get_db():
    """Retorna uma instância de PostgresDb centralizada conforme documentação do Agno."""
    db_url = os.getenv("DATABASE_URL")
    print("Conectando ao banco de dados para gerenciamento de sessões...")
    return PostgresDb(
        db_url=db_url,
        session_table="agent_sessions",
        knowledge_table="agent_knowledge_metadata" # Metadados do conhecimento
    )

def get_engine():
    """Retorna o engine do SQLAlchemy para operações diretas no banco."""
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        return None
    # Remove query params if present for SQL Alchemy engine
    return create_engine(db_url.split("?")[0])

def init_blueprint_table():
    """Cria a tabela de blueprints se ela não existir."""
    engine = get_engine()
    if not engine: return
    
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS public.style_blueprints (
                id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                creator_name TEXT NOT NULL,
                blueprint_name TEXT NOT NULL,
                description TEXT,
                blueprint_json JSONB NOT NULL,
                created_at TIMESTAMPTZ DEFAULT now()
            );
        """))
        conn.commit()

def init_scripts_table():
    """Cria a tabela de roteiros gerados se ela não existir."""
    engine = get_engine()
    if not engine: return
    
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS public.generated_scripts (
                id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                topic TEXT NOT NULL,
                hook TEXT,
                script_content TEXT NOT NULL,
                blueprint_id UUID REFERENCES public.style_blueprints(id),
                created_at TIMESTAMPTZ DEFAULT now()
            );
        """))
        conn.commit()

def save_blueprint(creator_name: str, blueprint_name: str, description: str, blueprint_json: dict):
    """Salva um novo style blueprint no banco de dados."""
    engine = get_engine()
    if not engine: return
    
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO public.style_blueprints (creator_name, blueprint_name, description, blueprint_json)
            VALUES (:creator, :name, :desc, :json)
        """), {
            "creator": creator_name,
            "name": blueprint_name,
            "desc": description,
            "json": json.dumps(blueprint_json)
        })
        conn.commit()

def list_blueprints():
    """Lista todos os blueprints salvos."""
    engine = get_engine()
    if not engine: return []
    
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id, creator_name, blueprint_name, description, created_at FROM public.style_blueprints ORDER BY created_at DESC"))
        return result.all()

def get_blueprint_by_id(blueprint_id: str):
    """Recupera um blueprint completo por ID, incluindo o blueprint_json."""
    engine = get_engine()
    if not engine: return None
    
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id, creator_name, blueprint_name, description, blueprint_json, created_at FROM public.style_blueprints WHERE id = :id"), {"id": blueprint_id})
        return result.first()

def save_script(topic: str, hook: str, script_content: str, blueprint_id: str = None):
    """Salva um roteiro gerado no banco de dados."""
    engine = get_engine()
    if not engine: return
    
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO public.generated_scripts (topic, hook, script_content, blueprint_id)
            VALUES (:topic, :hook, :content, :blueprint_id)
        """), {
            "topic": topic,
            "hook": hook if hook else None,
            "content": script_content,
            "blueprint_id": blueprint_id if blueprint_id else None
        })
        conn.commit()

def list_scripts():
    """Lista todos os roteiros gerados."""
    engine = get_engine()
    if not engine: return []
    
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                s.id, 
                s.topic, 
                s.hook, 
                s.script_content,
                s.blueprint_id,
                s.created_at,
                b.blueprint_name,
                b.creator_name
            FROM public.generated_scripts s
            LEFT JOIN public.style_blueprints b ON s.blueprint_id = b.id
            ORDER BY s.created_at DESC
        """))
        return result.all()

def get_script_by_id(script_id: str):
    """Recupera um roteiro completo por ID."""
    engine = get_engine()
    if not engine: return None
    
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                s.id, 
                s.topic, 
                s.hook, 
                s.script_content,
                s.blueprint_id,
                s.created_at,
                b.blueprint_name,
                b.creator_name
            FROM public.generated_scripts s
            LEFT JOIN public.style_blueprints b ON s.blueprint_id = b.id
            WHERE s.id = :id
        """), {"id": script_id})
        return result.first()
