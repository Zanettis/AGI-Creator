import streamlit as st
from agents.factories import get_enhanced_analysis_agent
from tools.file_tools import list_creator_folders
from agents.storage import save_blueprint
import uuid

st.set_page_config(page_title="Analysis Lab", layout="wide")

st.title("🔬 Analysis Lab")
st.markdown("Extraia o 'Blueprint' de sucesso de qualquer criador a partir das transcrições.")

# Initialize Session State for the agent
if "analysis_session_id" not in st.session_state:
    st.session_state.analysis_session_id = str(uuid.uuid4())

if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []

# Sidebar options
with st.sidebar:
    st.header("Configurações")
    folders = list_creator_folders()
    selected_creator = st.selectbox("Selecione o Criador", folders if isinstance(folders, list) else [])
    
    if st.button("Limpar Histórico"):
        st.session_state.analysis_history = []
        st.rerun()

    # Phase 1: Save Blueprint logic
    if st.session_state.get("analysis_history"):
        last_assistant_msg = next((m for m in reversed(st.session_state.analysis_history) if m["role"] == "assistant"), None)
        if last_assistant_msg:
            st.divider()
            st.subheader("💾 Salvar Blueprint")
            bp_name = st.text_input("Nome do Blueprint", value=f"Estilo {selected_creator}")
            bp_desc = st.text_area("Descrição (opcional)", placeholder="Ex: Padrão de hooks agressivos")
            if st.button("Confirmar Salvamento"):
                # Extract structured data from last assistant message
                content = last_assistant_msg["content"]
                if isinstance(content, dict) and 'hook_patterns' in content:
                    # Structured blueprint - save as-is
                    blueprint_data = content
                else:
                    # Unstructured - wrap in legacy format
                    blueprint_data = {"analysis": str(content)}
                
                save_blueprint(
                    creator_name=selected_creator,
                    blueprint_name=bp_name,
                    description=bp_desc,
                    blueprint_json=blueprint_data
                )
                st.success(f"Blueprint '{bp_name}' salvo no Vault!")

# Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🤖 Analista")
    user_input = st.text_area("O que você quer analisar?", placeholder="Ex: Analise o hook dos últimos 3 vídeos e identifique o padrão.")
    
    if st.button("Analisar"):
        if user_input:
            agent = get_enhanced_analysis_agent(session_id=st.session_state.analysis_session_id)
            with st.spinner("Analisando padrões..."):
                # Formata o prompt incluindo o criador selecionado
                full_prompt = f"Criador selecionado: {selected_creator}\n\nPergunta do usuário: {user_input}"
                response = agent.run(full_prompt)
                
                # Handle structured response from StyleBlueprint
                if hasattr(response.content, 'model_dump'):
                    # Pydantic model response
                    content_data = response.content.model_dump()
                elif isinstance(response.content, dict):
                    # Already a dict
                    content_data = response.content
                else:
                    # Fallback to string
                    content_data = str(response.content)
                
                st.session_state.analysis_history.append({"role": "user", "content": user_input})
                st.session_state.analysis_history.append({"role": "assistant", "content": content_data})
        else:
            st.warning("Por favor, digite uma pergunta.")

with col2:
    st.subheader("📜 Resultados & Insights")
    for msg in reversed(st.session_state.analysis_history):
        if msg["role"] == "assistant":
            content = msg['content']
            
            # Display structured blueprint if available
            if isinstance(content, dict) and 'hook_patterns' in content:
                st.markdown("**Analista (Blueprint Estruturado):**")
                
                st.markdown(f"**🎯 Hook Patterns:**")
                for hook in content.get('hook_patterns', []):
                    st.markdown(f"- {hook}")
                
                st.markdown(f"**🎤 Tone:** {content.get('tone', 'N/A')}")
                st.markdown(f"**📐 Structure:** {content.get('structure', 'N/A')}")
                
                if content.get('key_phrases'):
                    st.markdown(f"**💬 Key Phrases:**")
                    for phrase in content['key_phrases']:
                        st.markdown(f"- {phrase}")
                
                if content.get('pacing'):
                    st.markdown(f"**⏱️ Pacing:** {content['pacing']}")
                
                if content.get('content_themes'):
                    st.markdown(f"**📚 Content Themes:** {', '.join(content['content_themes'])}")
                
                if content.get('engagement_tactics'):
                    st.markdown(f"**🎯 Engagement Tactics:**")
                    for tactic in content['engagement_tactics']:
                        st.markdown(f"- {tactic}")
            else:
                # Display as plain text (backward compatibility)
                st.markdown(f"**Analista:**\n{content}")
            
            st.divider()
        else:
            st.markdown(f"*Você: {msg['content']}*")
