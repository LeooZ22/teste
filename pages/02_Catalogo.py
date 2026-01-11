import streamlit as st
from firebase_config import init_firebase

db = init_firebase()

st.title("🐾 Catálogo de Animais para Adoção")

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
    margin-bottom: 20px;
}

.selecionado {
    border: 3px solid #4CAF50;
}

.card img {
    width: 100%;
    height: 220px;
    object-fit: cover;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ================== DADOS ==================
animais = [
    {"id": "1", "nome": "Mia", "tipo": "Gato", "idade": "2 anos", "img": "assets/gato1.jpg"},
    {"id": "2", "nome": "Luna", "tipo": "Gato", "idade": "1 ano", "img": "assets/gato2.jpg"},
    {"id": "3", "nome": "Nina", "tipo": "Gato", "idade": "3 anos", "img": "assets/gato3.jpg"},
    {"id": "4", "nome": "Thor", "tipo": "Gato", "idade": "2 anos", "img": "assets/gato4.jpg"},
    {"id": "5", "nome": "Simba", "tipo": "Gato", "idade": "4 meses", "img": "assets/gato5.jpg"},
    {"id": "6", "nome": "Mel", "tipo": "Gato", "idade": "1 ano", "img": "assets/gato6.jpg"},
    {"id": "7", "nome": "Oliver", "tipo": "Gato", "idade": "3 meses", "img": "assets/gato7.jpg"},
    {"id": "8", "nome": "Bella", "tipo": "Gato", "idade": "2 anos", "img": "assets/gato8.jpg"},
    {"id": "9", "nome": "Max", "tipo": "Gato", "idade": "5 anos", "img": "assets/gato9.jpg"},
]

# ================== ESTADO ==================
if "animal_selecionado" not in st.session_state:
    st.session_state.animal_selecionado = None

# ================== GRID ==================
cols = st.columns(3)

for i, animal in enumerate(animais):
    with cols[i % 3]:

        selecionado = (
            st.session_state.animal_selecionado
            and st.session_state.animal_selecionado["id"] == animal["id"]
        )

        card_class = "card selecionado" if selecionado else "card"

        st.markdown(f"<div class='{card_class}'>", unsafe_allow_html=True)
        st.image(animal["img"], width="stretch")
        st.markdown(f"### {animal['nome']}")
        st.markdown(f"🐱 {animal['tipo']}")
        st.markdown(f"📅 {animal['idade']}")

        if st.button("✅ Selecionar", key=f"sel_{animal['id']}"):
            st.session_state.animal_selecionado = animal
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

# ================== FORMULÁRIO ==================
st.divider()
st.subheader("📅 Dados para Agendamento")

if st.session_state.animal_selecionado:
    st.success(
        f"Animal selecionado: **{st.session_state.animal_selecionado['nome']}**"
    )

    with st.form("form_agendamento"):
        nome = st.text_input("Nome")
        email = st.text_input("E-mail")
        telefone = st.text_input("Telefone")

        submit = st.form_submit_button("Agendar Adoção")

        if submit:
            if nome and email and telefone:
                animal = st.session_state.animal_selecionado

                db.collection("agendamentos").add({
                    "animal_id": animal["id"],
                    "animal_nome": animal["nome"],
                    "nome": nome,
                    "email": email,
                    "telefone": telefone
                })

                st.success("✅ Agendamento realizado com sucesso!")
                st.session_state.animal_selecionado = None
                st.rerun()
            else:
                st.warning("⚠️ Preencha todos os campos")
else:
    st.info("👆 Selecione um animal acima para continuar")
