import os
from dotenv import load_dotenv
from agents.factories import get_assistant_agent as get_assistant

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

def main():
    # Inicializar o agente
    assistant = get_assistant()
    
    # Executar uma consulta de teste
    assistant.print_response("Olá! Quem é você e o que você pode fazer?")

if __name__ == "__main__":
    main()
