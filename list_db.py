import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def list_tables():
    db_url = os.getenv("DATABASE_URL")
    engine = create_engine(db_url.split("?")[0])
    with engine.connect() as conn:
        print("--- Listagem de Tabelas ---")
        query = text("""
            SELECT table_schema, table_name 
            FROM information_schema.tables 
            WHERE table_schema NOT IN ('information_schema', 'pg_catalog')
            ORDER BY table_schema, table_name
        """)
        result = conn.execute(query)
        for row in result:
            print(f"Esquema: {row[0]}, Tabela: {row[1]}")
            try:
                # Tenta contar as linhas de cada tabela encontrada
                count_res = conn.execute(text(f'SELECT count(*) FROM "{row[0]}"."{row[1]}"'))
                print(f"  -> Linhas: {count_res.scalar()}")
            except Exception as e:
                print(f"  -> Erro ao contar: {e}")

if __name__ == "__main__":
    list_tables()
