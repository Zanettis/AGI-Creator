import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

db_url = os.getenv("DATABASE_URL")

def check_db():
    try:
        conn = psycopg2.connect(db_url)
        cur = conn.cursor()
        print("Conectado ao banco de dados com sucesso.")
        
        # Tentar habilitar pgvector
        try:
            cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            conn.commit()
            print("Extensão 'vector' habilitada ou já existente.")
        except Exception as e:
            conn.rollback()
            print(f"Erro ao tentar habilitar pgvector: {e}")
            print("DICA: Certifique-se de que seu usuário tem permissões de superusuário ou que o provedor (Supabase) permite extensões.")
            
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Erro de conexão: {e}")

if __name__ == "__main__":
    check_db()
