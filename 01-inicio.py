import streamlit as st

#st.set_page_config(page_title="Página Inicial", layout="wide")

# Proteção (ninguém entra sem login)
#if "logado" not in st.session_state or not st.session_state.logado:
#    st.warning("Você precisa estar logado.")
#   st.switch_page("app.py")

# ================== CSS ==================
st.markdown("""
<style>
.card {
    background-color: #1f191f;
    border-radius: 15px;
    padding: 10px;
    text-align: center;
    color: white;
    box-shadow: 0 10px 25px rgba(0,0,0,0.4);
    transition: transform 0.3s;
}

.card:hover {
    transform: scale(1.03);
}

.card img {
    width: 100%;
    height: 260px;
    object-fit: cover;
    border-radius: 12px;
}

.card h2 {
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)



# ================== CONTEÚDO ==================
st.title("🐾 Bem-vindo ao Sistema de Adoção de Animais")
st.write("Escolha uma opção abaixo para continuar:")

col1, col2, col3 = st.columns(3)

# ================== CATÁLOGO ==================
if st.button("📋 Ver Catálogo", width="stretch"):
    st.switch_page("pages/02_Catalogo.py")

if st.button("📍 Nossa Localização", width="stretch"):
    st.switch_page("pages/03_Localização.py")

if st.button("👥 Quem Somos", width="stretch"):
    st.switch_page("pages/04_Quem_somos.py")
    
with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.image("assets/catalogo.jpg", use_container_width=True)
    if st.button("📋 Ver Catálogo", use_container_width=True):
        st.switch_page("pages/02_Catalogo.py")
    st.markdown("</div>", unsafe_allow_html=True)

# ================== LOCALIZAÇÃO ==================
with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.image("assets/localizacao.jpg", use_container_width=True)
    if st.button("📍 Nossa Localização", use_container_width=True):
        st.switch_page("pages/03_Localização.py")
    st.markdown("</div>", unsafe_allow_html=True)

# ================== QUEM SOMOS ==================
with col3:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.image("assets/quem_somos.jpg", use_container_width=True)
    if st.button("👥 Quem Somos", use_container_width=True):
        st.switch_page("pages/04_Quem_somos.py")
    st.markdown("</div>", unsafe_allow_html=True)

