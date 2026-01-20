import os
import asyncio
from agno.vectordb.pgvector import PgVector
from agno.knowledge.embedder.fastembed import FastEmbedEmbedder
from dotenv import load_dotenv

load_dotenv()

async def test_search():
    db_url = os.getenv("DATABASE_URL")
    vector_db = PgVector(
        table_name="agent_knowledge",
        db_url=db_url,
        schema="ai",
        embedder=FastEmbedEmbedder()
    )
    
    query = "O que o Jeff diz sobre Dragon Flags?"
    print(f"Buscando por: {query}")
    results = await vector_db.async_search(query=query, limit=2)
    
    print(f"Resultados encontrados: {len(results)}")
    for i, doc in enumerate(results, 1):
        print(f"\n--- Resultado {i} ---")
        print(f"Conteúdo: {doc.content[:200]}...")

if __name__ == "__main__":
    asyncio.run(test_search())
