import streamlit as st
from auth import cadastrar, login, usuarios

st.set_page_config(
    page_title="Sistema de Login",
    page_icon="🗝️"
)

st.title("Sistema de Login")
st.write(f"Usuários cadastrados: {len(usuarios)}")

if "logado" not in st.session_state:
    st.session_state["logado"] = False

st.sidebar.title("Menu")
menu = st.sidebar.selectbox(
    "Escolha uma opção",
    ["Cadastrar", "Login"]
)

if menu == "Cadastrar":
    usuario = st.text_input("Usuário")
    senha = st.text_input("Senha", type="password")

    if st.button("Cadastrar"):
        resultado = cadastrar(usuario, senha)

        if resultado:
            st.success("Usuário cadastrado")
        else:
            st.error("Erro ao cadastrar")
        
if menu == "Login":
    if st.session_state["logado"]:
        st.subheader(f"Você está logado")

        if st.button("Logout"):
            st.session_state["logado"] = False
            st.info("Logout realizado")
            st.rerun()

    else:
        usuario = st.text_input("Usuário")
        senha = st.text_input("Senha", type="password")

        if st.button("Entrar"):
            resultado = login(usuario, senha)

            if resultado:
                st.session_state["logado"] = True
                st.success("Login realizado")
                st.rerun()
            else:
                st.error("Usuário ou senha incorretos")
