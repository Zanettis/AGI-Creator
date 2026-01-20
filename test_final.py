from agents.factories import get_assistant_agent as get_assistant
import uuid

def test_rag_and_memory():
    # 1. Testa RAG
    print("\n--- Testando RAG ---")
    assistant = get_assistant()
    assistant.print_response("O que o Jeff Nippard diz sobre dragon flags?", markdown=True)

    # 2. Testa Memória (Persistência)
    print("\n--- Testando Memória (Sessão Persistente) ---")
    session_id = str(uuid.uuid4())
    
    # Primeira interação
    print(f"Sessão: {session_id}")
    assistant.print_response("Meu nome é Carlos e sou um entusiasta de musculação.", session_id=session_id)
    
    # Segunda interação (nova instância do agente, mesmo session_id)
    print("\n--- Segunda interação (mesma sessão) ---")
    new_assistant = get_assistant()
    new_assistant.print_response("Qual é o meu nome e qual o meu interesse?", session_id=session_id)

if __name__ == "__main__":
    test_rag_and_memory()
