import streamlit as st
from agents.factories import get_copywriter_agent
from agents.storage import list_blueprints, save_script
import uuid

st.set_page_config(page_title="Studio", layout="wide")

st.title("✍️ Studio")
st.markdown("Crie roteiros persuasivos modelando estilos de sucesso.")

# Initialize Session States
if "studio_session_id" not in st.session_state:
    st.session_state.studio_session_id = str(uuid.uuid4())

if "topic" not in st.session_state:
    st.session_state.topic = ""

if "manual_style" not in st.session_state:
    st.session_state.manual_style = ""

if "research_output" not in st.session_state:
    st.session_state.research_output = ""

if "style_blueprint_data" not in st.session_state:
    st.session_state.style_blueprint_data = None

if "hooks_output" not in st.session_state:
    st.session_state.hooks_output = ""

if "final_script" not in st.session_state:
    st.session_state.final_script = ""

# Sidebar: Topic & Style Selection
with st.sidebar:
    st.header("🎯 Configuração Base")
    st.session_state.topic = st.text_input("Sobre o que vamos escrever?", value=st.session_state.topic, placeholder="Ex: Benefícios do café")
    
    st.divider()
    st.subheader("🎨 Estilo & Blueprint")
    
    # Check if coming from Vault with a selected blueprint
    if "vault_selected_blueprint" in st.session_state and st.session_state.vault_selected_blueprint:
        vault_bp = st.session_state.vault_selected_blueprint
        st.success(f"✅ Blueprint carregado do Vault: **{vault_bp['blueprint_name']}**")
        st.session_state.style_blueprint_data = vault_bp
        if st.button("❌ Limpar Blueprint do Vault"):
            st.session_state.vault_selected_blueprint = None
            st.session_state.style_blueprint_data = None
            st.rerun()
    else:
        # Try to load blueprints from DB
        try:
            blueprints = list_blueprints()
        except Exception:
            blueprints = []
            
        bp_options = ["Nenhum (Usar texto livre)"] + [f"{b.blueprint_name} ({b.creator_name})" for b in blueprints]
        selected_bp_label = st.selectbox("Selecione um Blueprint salvo", bp_options)
        
        if selected_bp_label != "Nenhum (Usar texto livre)":
            idx = bp_options.index(selected_bp_label) - 1
            bp = blueprints[idx]
            st.session_state.style_blueprint_data = bp
            st.info(f"Usando blueprint: {bp.blueprint_name}")
        else:
            st.session_state.style_blueprint_data = None
            st.session_state.manual_style = st.text_input("Ou digite um estilo manual", value=st.session_state.manual_style, placeholder="Ex: Jeff Nippard")

# Tabs for the workflow
tabs = st.tabs(["🔍 Research", "🎨 Style Info", "🎣 Hooks", "🎬 Final Script"])

# Tab 1: Research
with tabs[0]:
    st.subheader("1. Pesquisa de Conteúdo")
    if st.button("Executar Pesquisa 🔥"):
        if st.session_state.topic:
            agent = get_copywriter_agent(session_id=st.session_state.studio_session_id)
            with st.spinner("Pesquisando fatos curiosos e argumentos..."):
                prompt = f"Realize a 'Etapa 1: Pesquisa' para o assunto: {st.session_state.topic}. Gere um relatório completo com fatos curiosos, dados e referências conforme suas instruções."
                response = agent.run(prompt)
                st.session_state.research_output = response.content
        else:
            st.warning("Defina o tópico no menu lateral.")
    
    st.session_state.research_output = st.text_area("Relatório de Pesquisa (Editável)", value=st.session_state.research_output, height=350)

# Tab 2: Style Info
with tabs[1]:
    st.subheader("2. Definição de Estilo")
    if st.session_state.style_blueprint_data:
        # Get blueprint JSON data
        if hasattr(st.session_state.style_blueprint_data, 'blueprint_json'):
            bp_json = st.session_state.style_blueprint_data.blueprint_json
        elif isinstance(st.session_state.style_blueprint_data, dict):
            bp_json = st.session_state.style_blueprint_data.get('blueprint_json', {})
        else:
            bp_json = {}
        
        # Display creator info
        creator_name = getattr(st.session_state.style_blueprint_data, 'creator_name', 
                              st.session_state.style_blueprint_data.get('creator_name', 'N/A'))
        description = getattr(st.session_state.style_blueprint_data, 'description',
                             st.session_state.style_blueprint_data.get('description', ''))
        
        st.write(f"**Criador:** {creator_name}")
        if description:
            st.write(f"**Descrição:** {description}")
        
        st.divider()
        
        # Display structured blueprint if available
        if isinstance(bp_json, dict) and 'hook_patterns' in bp_json:
            st.markdown("### 📋 Blueprint Estruturado")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**🎯 Hook Patterns:**")
                for hook in bp_json.get('hook_patterns', []):
                    st.markdown(f"- {hook}")
                
                st.markdown(f"**🎤 Tone:** {bp_json.get('tone', 'N/A')}")
                
                if bp_json.get('pacing'):
                    st.markdown(f"**⏱️ Pacing:** {bp_json['pacing']}")
            
            with col2:
                st.markdown(f"**📐 Structure:** {bp_json.get('structure', 'N/A')}")
                
                if bp_json.get('content_themes'):
                    st.markdown("**📚 Content Themes:**")
                    for theme in bp_json['content_themes']:
                        st.markdown(f"- {theme}")
            
            if bp_json.get('key_phrases'):
                st.markdown("**💬 Key Phrases:**")
                phrases_text = ", ".join(f'"{phrase}"' for phrase in bp_json['key_phrases'][:5])
                st.markdown(phrases_text)
            
            if bp_json.get('engagement_tactics'):
                st.markdown("**🎯 Engagement Tactics:**")
                for tactic in bp_json['engagement_tactics']:
                    st.markdown(f"- {tactic}")
        else:
            # Fallback for old format or unstructured data
            st.markdown("### 📄 Blueprint (Formato Legado)")
            st.write(bp_json if isinstance(bp_json, str) else bp_json.get("analysis", bp_json))
    else:
        st.info("Usando estilo manual: " + (st.session_state.manual_style or "Nenhum definido"))


# Tab 3: Hooks
with tabs[2]:
    st.subheader("3. Sugestão de Hooks")
    if st.button("Gerar 10 Hooks 🚀"):
        if st.session_state.research_output:
            agent = get_copywriter_agent(session_id=st.session_state.studio_session_id)
            style_str = str(st.session_state.style_blueprint_data.blueprint_json) if st.session_state.style_blueprint_data else st.session_state.manual_style
            with st.spinner("Criando hooks persuasivos..."):
                prompt = f"Com base nesta pesquisa:\n{st.session_state.research_output}\n\nE seguindo este estilo:\n{style_str}\n\nSugira 10 HOOKS impactantes (em inglês) seguindo suas instruções."
                response = agent.run(prompt)
                st.session_state.hooks_output = response.content
        else:
            st.warning("Execute a pesquisa na Tab 1 primeiro.")
    
    st.session_state.hooks_output = st.text_area("Hooks Sugeridos (Editável)", value=st.session_state.hooks_output, height=250)

# Tab 4: Final Script
with tabs[3]:
    st.subheader("4. Roteiro Final")
    selected_hook = st.text_input("Qual hook você escolheu?", placeholder="Cole aqui o hook aprovado")
    if st.button("Gerar Roteiro Completo 🎬"):
        if selected_hook:
            agent = get_copywriter_agent(session_id=st.session_state.studio_session_id)
            style_str = str(st.session_state.style_blueprint_data.blueprint_json) if st.session_state.style_blueprint_data else st.session_state.manual_style
            with st.spinner("Escrevendo o roteiro final imitando o estilo..."):
                prompt = f"Escreva o Reels completo (em inglês, 150-250 palavras) usando o hook: '{selected_hook}'. Use este estilo como base:\n{style_str}"
                response = agent.run(prompt)
                st.session_state.final_script = response.content
        else:
            st.warning("Selecione/Cole um hook primeiro.")
    
    st.markdown("---")
    st.markdown(st.session_state.final_script)
    
    # Save Script Section
    if st.session_state.final_script:
        st.divider()
        st.subheader("💾 Salvar Roteiro no Vault")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            script_note = st.text_input("Nota/Identificação (opcional)", placeholder="Ex: Roteiro sobre café - versão final")
        with col2:
            if st.button("💾 Salvar", type="primary", use_container_width=True):
                # Get blueprint ID if available
                blueprint_id = None
                if st.session_state.style_blueprint_data:
                    if hasattr(st.session_state.style_blueprint_data, 'id'):
                        blueprint_id = str(st.session_state.style_blueprint_data.id)
                    elif isinstance(st.session_state.style_blueprint_data, dict):
                        blueprint_id = st.session_state.style_blueprint_data.get('id')
                
                # Save script
                save_script(
                    topic=st.session_state.topic or "Sem tópico definido",
                    hook=selected_hook if selected_hook else "Sem hook",
                    script_content=st.session_state.final_script,
                    blueprint_id=blueprint_id
                )
                st.success("✅ Roteiro salvo no Vault com sucesso!")
