from agno.playground import Playground, serve_playground_app
from agents.factories import get_copywriter_agent, get_assistant_agent
from dotenv import load_dotenv

load_dotenv()

# Inicializa os agentes usando as novas factories
assistant = get_assistant_agent()
copywriter = get_copywriter_agent()

# Cria o app do Playground com ambos os agentes
app = Playground(agents=[assistant, copywriter]).get_app()

if __name__ == "__main__":
    serve_playground_app("team_playground:app", reload=True)
