import streamlit as st

st.set_page_config(layout="wide")

st.title("🐾 Bem-vindo ao Sistema de Adoção de Animais")
st.write("Escolha uma opção abaixo para continuar:")

coluna = st.columns(3)
coluna[0].image("assets/cat.gif")
coluna[1].image("assets/cat2.gif")
coluna[2].image("assets/cat3.gif")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/catalogo.jpg", use_container_width=True)
    if st.button("📋 Ver Catálogo", key="catalogo", use_container_width=True):
        st.switch_page("pages/02_Catalogo.py")

with col2:
    st.image("assets/localizacao.jpg", use_container_width=True)
    if st.button("📍 Nossa Localização", key="localizacao", use_container_width=True):
        st.switch_page("pages/03_Localizacao.py")

with col3:
    st.image("assets/quem_somos.jpg", use_container_width=True)
    if st.button("👥 Quem Somos", key="quem_somos", use_container_width=True):
        st.switch_page("pages/04_Quem_somos.py")
#fim