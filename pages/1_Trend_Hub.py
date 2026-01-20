import streamlit as st
from agents.factories import get_trend_agent
import uuid

st.set_page_config(page_title="Trend Hub", layout="wide")

st.title("⚡ Trend Hub")
st.markdown("Descubra o que é viral agora e gere ideias de conteúdo baseadas em 'Hype'.")

if "trend_session_id" not in st.session_state:
    st.session_state.trend_session_id = str(uuid.uuid4())

if "trend_history" not in st.session_state:
    st.session_state.trend_history = []

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("🔍 Descoberta")
    niche = st.text_input("Nicho / Assunto", placeholder="Ex: IA, Fitness, Biohacking")
    platform = st.multiselect("Plataformas", ["Web (Geral)", "X (Twitter)", "Reddit", "YouTube"], default=["Web (Geral)"])
    
    if st.button("Buscar Tendências"):
        if niche:
            agent = get_trend_agent(session_id=st.session_state.trend_session_id)
            with st.spinner(f"Vasculhando o hype sobre {niche}..."):
                platforms_str = ", ".join(platform)
                prompt = f"Encontre as tendências mais recentes sobre {niche} focando nas plataformas: {platforms_str}."
                response = agent.run(prompt)
                st.session_state.trend_history.append({"role": "user", "content": prompt})
                st.session_state.trend_history.append({"role": "assistant", "content": response.content})
        else:
            st.warning("Insira um nicho para pesquisar.")

with col2:
    st.subheader("📈 Insights de Hype")
    for msg in reversed(st.session_state.trend_history):
        if msg["role"] == "assistant":
            st.markdown(msg["content"])
            st.divider()
