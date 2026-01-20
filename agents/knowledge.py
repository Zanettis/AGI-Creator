import os
import json
import asyncio
from agno.knowledge import Knowledge
from agno.knowledge.reader.json_reader import JSONReader
from agno.vectordb.pgvector import PgVector
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv("DATABASE_URL")

from agno.knowledge.embedder.fastembed import FastEmbedEmbedder
from agno.knowledge.embedder.openai import OpenAIEmbedder

def get_embedder():
    """Retorna o embedder baseado na configuração de ambiente."""
    embedder_type = os.getenv("EMBEDDER_TYPE", "fastembed").lower()
    print(f"Configurando embedder: {embedder_type}")
    
    if embedder_type == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("AVISO: OPENAI_API_KEY não encontrada. Revertendo para FastEmbedEmbedder.")
            return FastEmbedEmbedder()
        return OpenAIEmbedder(id="text-embedding-3-small")
    
    return FastEmbedEmbedder()

# Configuração do storage vetorial (PgVector) com Embedder Modular
vector_db = PgVector(
    table_name="agent_knowledge",
    db_url=db_url or "postgresql://postgres:postgres@localhost:5432/agnocreator",
    schema="ai",
    embedder=get_embedder()
)

# Configuração da Base de Conhecimento
knowledge_base = Knowledge(
    vector_db=vector_db,
    readers={".json": JSONReader(chunk=True)}, # Habilitamos chunking para melhor RAG
)

async def load_knowledge(recreate=False):
    """Carrega ou atualiza a base de conhecimento de forma assíncrona."""
    print(f"Iniciando carga de conhecimento... Recreate={recreate}")
    
    json_path = "jeffnippard.json"
    
    # Validação do arquivo JSON
    if not os.path.exists(json_path):
        print(f"ERRO: Arquivo {json_path} não encontrado.")
        return

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            json.load(f)
        print(f"Arquivo {json_path} validado com sucesso.")
    except json.JSONDecodeError as e:
        print(f"ERRO: Arquivo {json_path} contém JSON inválido: {e}")
        return
    except Exception as e:
        print(f"ERRO ao ler {json_path}: {e}")
        return

    try:
        if recreate:
            print("Removendo tabela antiga para garantir dimensões corretas...")
            from sqlalchemy import create_engine, text
            engine = create_engine(db_url.split("?")[0])
            with engine.connect() as conn:
                conn.execute(text("DROP TABLE IF EXISTS ai.agent_knowledge CASCADE"))
                conn.commit()
            print("Recriando tabela de vetores...")
            vector_db.create()
        
        # Adiciona o conteúdo do arquivo JSON
        print(f"Indexando {json_path}...")
        await knowledge_base.add_contents_async(paths=[json_path], upsert=True)
        print("Base de conhecimento carregada com sucesso.")
    except Exception as e:
        print(f"Erro ao carregar conhecimento: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(load_knowledge(recreate=True))
