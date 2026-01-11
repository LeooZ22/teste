import streamlit as st

st.set_page_config(page_title="Nossa Localização", layout="wide")

st.title("📍 Nossa Localização")
st.write("Veja abaixo onde estamos localizados e como chegar até nós.")

# ================== DADOS DA LOCALIZAÇÃO ==================
endereco = """
**Endereço:**  
Av. dos Estudantes, 5055, Cidade Universitária  
Rondonópolis - MT, CEP: 78736-900
"""

# ================== LAYOUT EM COLUNAS ==================
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏢 Informações")
    st.markdown(endereco)

    st.markdown("""
    **Horário de Atendimento:**  
    🕘 Segunda a Sexta: 08h às 17h  

    **Contato:**  
    📞 (66) 99999-9999  
    📧 contato@adocaoanimais.org
    """)

with col2:
    st.image(
        "assets/house.gif",
        caption="Nosso ambiente",
        use_container_width=True
    )

st.divider()

st.info("🐾 Estamos prontos para te receber e ajudar você a encontrar um novo amigo!")
