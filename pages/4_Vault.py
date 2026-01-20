import streamlit as st
from agents.storage import list_blueprints, get_blueprint_by_id
import pandas as pd

st.set_page_config(page_title="Vault", layout="wide")

st.title("🗄️ Vault")
st.markdown("Gerencie seus Blueprints de estilo e histórico de criações.")

tabs = st.tabs(["💎 Style Blueprints", "📜 Script History"])

with tabs[0]:
    st.subheader("Blueprints de Sucesso")
    try:
        blueprints = list_blueprints()
        if blueprints:
            # Convert to list of dicts for display
            df_data = []
            for b in blueprints:
                df_data.append({
                    "ID": b.id,
                    "Criador": b.creator_name,
                    "Nome": b.blueprint_name,
                    "Descrição": b.description,
                    "Criado em": b.created_at
                })
            df = pd.DataFrame(df_data)
            st.dataframe(df, use_container_width=True)
            
            st.divider()
            selected_id = st.selectbox("Selecione um Blueprint para ver detalhes", [b.id for b in blueprints])
            if selected_id:
                # Load full blueprint with JSON
                bp_full = get_blueprint_by_id(selected_id)
                if bp_full:
                    st.info(f"Visualizando: **{bp_full.blueprint_name}**")
                    st.markdown(f"**Criador:** {bp_full.creator_name}")
                    st.markdown(f"**Descrição:** {bp_full.description}")
                    st.markdown(f"**Criado em:** {bp_full.created_at}")
                    
                    # Show blueprint content preview
                    with st.expander("Ver Conteúdo do Blueprint"):
                        st.json(bp_full.blueprint_json if isinstance(bp_full.blueprint_json, dict) else {"analysis": bp_full.blueprint_json})
                    
                    # Action buttons
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("🎬 Usar no Studio", type="primary", use_container_width=True):
                            # Load blueprint into session state for Studio
                            st.session_state.vault_selected_blueprint = {
                                "id": bp_full.id,
                                "creator_name": bp_full.creator_name,
                                "blueprint_name": bp_full.blueprint_name,
                                "description": bp_full.description,
                                "blueprint_json": bp_full.blueprint_json
                            }
                            st.success(f"Blueprint '{bp_full.blueprint_name}' carregado!")
                            st.switch_page("pages/3_Studio.py")
                    with col2:
                        if st.button("🗑️ Deletar", type="secondary", use_container_width=True):
                            st.warning("Funcionalidade de deletar em desenvolvimento.")

        else:
            st.info("Nenhum blueprint salvo ainda. Vá ao Analysis Lab para extrair alguns!")
    except Exception as e:
        st.error(f"Erro ao carregar blueprints: {e}")

with tabs[1]:
    st.subheader("Histórico de Roteiros")
    try:
        from agents.storage import list_scripts, get_script_by_id
        
        scripts = list_scripts()
        if scripts:
            # Convert to list of dicts for display
            df_data = []
            for s in scripts:
                # Format created_at for display
                created_str = s.created_at.strftime("%d/%m/%Y %H:%M") if hasattr(s.created_at, 'strftime') else str(s.created_at)
                
                df_data.append({
                    "ID": str(s.id)[:8] + "...",  # Shortened ID for display
                    "Tópico": s.topic,
                    "Hook": (s.hook[:50] + "...") if s.hook and len(s.hook) > 50 else (s.hook or "N/A"),
                    "Blueprint": s.blueprint_name if s.blueprint_name else "Sem blueprint",
                    "Criado em": created_str
                })
            
            df = pd.DataFrame(df_data)
            st.dataframe(df, use_container_width=True)
            
            st.divider()
            
            # Script details section
            selected_script_id = st.selectbox(
                "Selecione um roteiro para ver detalhes", 
                [s.id for s in scripts],
                format_func=lambda x: next((f"{s.topic} - {s.created_at.strftime('%d/%m/%Y')}" for s in scripts if s.id == x), str(x))
            )
            
            if selected_script_id:
                script = get_script_by_id(str(selected_script_id))
                if script:
                    st.info(f"**Tópico:** {script.topic}")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        if script.hook:
                            st.markdown(f"**🎣 Hook:** {script.hook}")
                    with col2:
                        if script.blueprint_name:
                            st.markdown(f"**🎨 Blueprint:** {script.blueprint_name} ({script.creator_name})")
                        else:
                            st.markdown("**🎨 Blueprint:** Nenhum")
                    
                    st.divider()
                    st.markdown("### 📜 Roteiro Completo")
                    st.markdown(script.script_content)
                    
                    # Action buttons
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        if st.button("📋 Copiar para Clipboard", use_container_width=True):
                            st.code(script.script_content, language="text")
                            st.info("Use Ctrl+C para copiar o texto acima")
                    with col2:
                        if st.button("🔄 Recriar no Studio", use_container_width=True):
                            st.session_state.topic = script.topic
                            st.session_state.final_script = script.script_content
                            st.success("Roteiro carregado! Vá para o Studio para editar.")
                    with col3:
                        if st.button("🗑️ Deletar", type="secondary", use_container_width=True):
                            st.warning("Funcionalidade de deletar em desenvolvimento.")
        else:
            st.info("Nenhum roteiro salvo ainda. Vá ao Studio para criar e salvar roteiros!")
    except Exception as e:
        st.error(f"Erro ao carregar roteiros: {e}")
