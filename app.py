import streamlit as st
import random
import string


# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Gerador de Senhas",
    page_icon="🔐",
    layout="centered"
)


# ==========================================
# TÍTULO
# ==========================================

st.title("🔐 Gerador de Senhas")

st.write(
    "Crie uma senha segura e personalizada."
)


# ==========================================
# TAMANHO DA SENHA
# ==========================================

tamanho = st.slider(
    "Tamanho da senha:",
    min_value=4,
    max_value=50,
    value=12
)


# ==========================================
# OPÇÕES
# ==========================================

st.subheader("Opções da senha")

minusculas = st.checkbox(
    "Letras minúsculas",
    value=True
)

maiusculas = st.checkbox(
    "Letras maiúsculas",
    value=True
)

numeros = st.checkbox(
    "Números",
    value=True
)

simbolos = st.checkbox(
    "Símbolos",
    value=True
)


# ==========================================
# FUNÇÃO PARA GERAR SENHA
# ==========================================

def gerar_senha(tamanho, minusculas, maiusculas, numeros, simbolos):

    caracteres = ""

    if minusculas:
        caracteres += string.ascii_lowercase

    if maiusculas:
        caracteres += string.ascii_uppercase

    if numeros:
        caracteres += string.digits

    if simbolos:
        caracteres += "!@#$%&*()-_=+[]{};:,.?/"


    # Verifica se existe algum caractere disponível

    if not caracteres:
        return ""


    # Gera a senha

    senha = ""

    for _ in range(tamanho):
        senha += random.choice(caracteres)

    return senha


# ==========================================
# BOTÃO GERAR
# ==========================================

if st.button(
    "🔄 Gerar Senha",
    use_container_width=True
):

    senha = gerar_senha(
        tamanho,
        minusculas,
        maiusculas,
        numeros,
        simbolos
    )


    if senha:

        st.session_state["senha"] = senha

        st.success("Senha gerada com sucesso!")

    else:

        st.error(
            "Selecione pelo menos uma opção."
        )


# ==========================================
# EXIBIR SENHA
# ==========================================

if "senha" in st.session_state:

    st.subheader("Sua senha")

    st.code(
        st.session_state["senha"],
        language=None
    )

    st.info(
        "Copie a senha acima para utilizá-la."
    )