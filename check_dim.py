import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def check_embedding_dim():
    db_url = os.getenv("DATABASE_URL")
    engine = create_engine(db_url.split("?")[0])
    with engine.connect() as conn:
        print("--- Estrutura da Coluna Embedding ---")
        # No PostgreSQL, para pgvector, o tipo é 'vector' e a dimensão fica no campo 'atttypmod' ou similar
        # Mas podemos pegar pelo information_schema ou pg_type
        query = text("""
            SELECT 
                a.attname as column_name,
                format_type(a.atttypid, a.atttypmod) as format_type
            FROM pg_attribute a
            JOIN pg_class t ON a.attrelid = t.oid
            JOIN pg_namespace n ON t.relnamespace = n.oid
            WHERE n.nspname = 'ai' 
              AND t.relname = 'agent_knowledge'
              AND a.attname = 'embedding';
        """)
        result = conn.execute(query)
        for row in result:
            print(f"Coluna: {row[0]}, Tipo Formatado: {row[1]}")

if __name__ == "__main__":
    check_embedding_dim()
