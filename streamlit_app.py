import streamlit as st
from streamlit_option_menu import option_menu
from google.cloud import firestore

if "logado" not in st.session_state: #validação para remover a barra lateral
    st.session_state.logado = False

# ================== CSS ==================
st.set_page_config(page_title="Adoção de Animais", layout="centered")
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #7e257e, #3a1c40);
}

.card {
    background-color: #1f191f;
    padding: 35px;
    border-radius: 12px;
    max-width: 380px;
    margin: auto;
    box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    color: white;
}

.title {
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 14px;
    color: #ccc;
    margin-bottom: 25px;
}

.stTextInput > div > div > input {
    background-color: #2a222a;
    color: white;
}

.stButton > button {
    width: 100%;
    background-color: #7e257e;
    color: white;
    border-radius: 6px;
    padding: 10px;
    font-size: 16px;
}

.stButton > button:hover {
    background-color: #9b3a9b;
}
</style>
""", unsafe_allow_html=True)

# ================== Conexão com a base de dados ==================
db = firestore.Client.from_service_account_json("firebase.json")

# ================== Cabeçalho da página ==================
st.markdown("<h1 style='text-align:center'>🐾 Sistema de adoção de animais</h1>", unsafe_allow_html=True)
st.divider()


optionmenu = option_menu(
    menu_title="Métodos de autencicação",
    options=["Login", "Cadastro"],
    icons=["box-arrow-in-right", "person-plus"],
    menu_icon="cast",
    styles={
        "container": {"padding": "1!important", "background-color": "#1F191F"},
        "icon": {"color": "white", "font-size": "15px"},
        "nav-link": {
            "font-size": "15px",
            "text-align": "left",
            "margin":"0px",
            "--hover-color": "#2C2A2AFF",
        },
        "nav-link-selected": {"background-color": "#7e257e"},
    },
)

# ================== Esconder menu lateral  ==================
# (por conta de ser a tela de login
def esconder_sidebar():             
    st.markdown("""
        <style>
        [data-testid="stSidebar"] {
            display: none;
        }
        </style>
    """, unsafe_allow_html=True)

if not st.session_state.logado: 
    esconder_sidebar()

# ================== Login ==================
if optionmenu == "Login":           
    with st.form("formlogar"):
        usuario = st.text_input("Preencha suas informações de login:", placeholder="Login")
        senha = st.text_input("Informe sua senha:",placeholder="Senha", type="password")
        btn_entrar = st.form_submit_button("Login",use_container_width=True)

    if btn_entrar:
            if not usuario or not senha:
                st.error("Preencha usuário e senha.")
            else:
                # Busca usuário no Firestore
                doc_ref = db.collection("usuarios").document(usuario)
                doc = doc_ref.get()

                if not doc.exists:
                    st.error("Usuário não encontrado.")
                else:
                    dados = doc.to_dict()

                    if dados["senha"] != senha:
                        st.error("Senha incorreta.")
                    else:
                        # LOGIN OK
                        st.session_state.logado = True
                        st.session_state.usuario = usuario
                        st.session_state.nome = dados["nome"]

                        # Redireciona para a página inicial
                        st.switch_page("pages/01_Pagina_inicial.py")

# ================== Cadastro ==================
if optionmenu == "Cadastro":        
    with st.form("formcadastro"):
        nome = st.text_input("Preencha seu nome completo:", placeholder="Nome Completo")
        idade = st.number_input("Informe sua idade:", placeholder="Idade", min_value=16, max_value=120, step=1) #verificação de idade mínima
        email = st.text_input("Informe seu e-mail:", placeholder="E-mail")
        usuario = st.text_input("Crie um nome de usuário:", placeholder="Nome de Usuário")
        senha = st.text_input("Crie uma senha:", placeholder="Senha", type="password")
        confirmar_senha = st.text_input("Confirme sua senha:", placeholder="Confirme a Senha", type="password")

        btn_cadastrar = st.form_submit_button("Cadastrar",use_container_width=True)

        #Verificações do cadastro e senha
        if btn_cadastrar:
            if nome and email and usuario and senha and confirmar_senha:
                if confirmar_senha == senha:
                    st.success("Cadastro realizado com sucesso!")
                    #Salvar os dados no Firestore
                    novoUsuario = db.collection("usuarios").document(usuario)
                    novoUsuario.set({
                        "nome": nome,  
                        "idade": idade,                    
                        "email": email,
                        "usuario": usuario,
                        "senha": senha
                    })
                else:
                    st.error("As senhas não coincidem.")
            else:
                st.error("Por favor, preencha todos os campos.")

"---"
 # ==================  ==================                     