import os
import asyncio
from agno.vectordb.pgvector import PgVector
from dotenv import load_dotenv

load_dotenv()

async def check_count():
    db_url = os.getenv("DATABASE_URL")
    vector_db = PgVector(
        table_name="agent_knowledge",
        db_url=db_url,
    )
    # Get the count of records
    # PgVector doesn't have a direct count method in some versions, 
    # so we'll use a direct query.
    # Actually, in Agno 2.x, PgVector uses sqlalchemy.
    from sqlalchemy import create_engine, text
    engine = create_engine(db_url.split("?")[0])
    with engine.connect() as conn:
        result = conn.execute(text("SELECT count(*) FROM ai.agent_knowledge"))
        count = result.scalar()
        print(f"Total documents in ai.agent_knowledge: {count}")

if __name__ == "__main__":
    asyncio.run(check_count())
