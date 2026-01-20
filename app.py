import streamlit as st
from streamlit_option_menu import option_menu
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(
    page_title="AGI-Creator Mission Control",
    page_icon="🚀",
    layout="wide",
)

# Custom CSS for premium feel
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: #262730;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

with st.sidebar:
    selected = option_menu(
        "AGI-Creator",
        ["Home", "Trend Hub", "Analysis Lab", "Studio", "Vault"],
        icons=["house", "lightning", "microscope", "pencil-square", "archive"],
        menu_icon="robot",
        default_index=0,
        styles={
            "container": {"padding": "5!important", "background-color": "#262730"},
            "icon": {"color": "orange", "font-size": "25px"},
            "nav-link": {"font-size": "16px", "text-align": "left", "margin": "0px", "--hover-color": "#eee"},
            "nav-link-selected": {"background-color": "#ff4b4b"},
        }
    )

if selected == "Home":
    st.title("🚀 AGI-Creator Mission Control")
    st.markdown("""
    Bem-vindo ao **AGI-Creator v2**. Esta é sua central de comando para criação de conteúdo viral.
    
    ### 🧭 Como usar:
    1. **Trend Hub**: Descubra o que está bombando agora na Web e Redes Sociais.
    2. **Analysis Lab**: Analise seus vídeos locais e extraia padrões de sucesso.
    3. **Studio**: Crie roteiros persuasivos usando o poder dos agentes.
    4. **Vault**: Acesse seu histórico de criações e canais monitorados.
    
    ---
    *Powered by Agno & Groq*
    """)

elif selected == "Trend Hub":
    st.switch_page("pages/1_Trend_Hub.py")

elif selected == "Analysis Lab":
    st.switch_page("pages/2_Analysis_Lab.py")

elif selected == "Studio":
    st.switch_page("pages/3_Studio.py")

elif selected == "Vault":
    st.switch_page("pages/4_Vault.py")
