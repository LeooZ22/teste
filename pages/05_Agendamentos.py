import streamlit as st
from firebase_config import init_firebase

db = init_firebase()

st.title("📅 Meus Agendamentos")

email_filtro = st.text_input("Digite seu e-mail para buscar seus agendamentos")

# 🔍 Botão de busca
buscar = st.button("🔍 Buscar")

if buscar:
    if not email_filtro:
        st.warning("Digite um e-mail para realizar a busca.")
    else:
        agendamentos = (
            db.collection("agendamentos")
            .where("email", "==", email_filtro)
            .stream()
        )

        encontrou = False

        for doc in agendamentos:
            encontrou = True
            dados = doc.to_dict()

            with st.expander(f"🐾 {dados['animal_nome']} - {dados['nome']}"):
                novo_nome = st.text_input(
                    "Nome", dados["nome"], key=f"nome_{doc.id}"
                )
                novo_telefone = st.text_input(
                    "Telefone", dados["telefone"], key=f"tel_{doc.id}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("💾 Atualizar", key=f"upd_{doc.id}"):
                        db.collection("agendamentos").document(doc.id).update({
                            "nome": novo_nome,
                            "telefone": novo_telefone
                        })
                        st.success("Atualizado com sucesso!")

                with col2:
                    if st.button("🗑️ Excluir", key=f"del_{doc.id}"):
                        db.collection("agendamentos").document(doc.id).delete()
                        st.warning("Agendamento excluído")

        if not encontrou:
            st.info("Nenhum agendamento encontrado para esse e-mail.")
