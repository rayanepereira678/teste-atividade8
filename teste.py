import streamlit as st
import base64

st.set_page_config(page_title="Perfil", layout="wide")


def get_base64_image(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()


# imagem whatsapp
zap_base64 = get_base64_image("Imagem do WhatsApp 2026-04-15 às 11:30:34 (1).png")


col_left, col_right = st.columns([3,1])

with col_left:

    st.markdown("""
    <div style='margin-bottom:30px; font-size:35px; font-weight:bold;'>
        Rayane
    </div>
    """, unsafe_allow_html=True)

    subcol1, subcol2 = st.columns([1,4])

    # FOTO
    with subcol1:
        st.image("rayane.png", width=220)

    # TEXTO
    with subcol2:
        st.markdown("""
        <div style="
            text-align: justify;
            font-size: 20px;
            line-height: 2.0;
        ">
            <b>Sobre Rayane:</b><br><br>

            Rayane, 17 anos, é uma jovem dedicada e determinada,
            com grande interesse em tecnologia, inovação
            e desenvolvimento pessoal.

            Destaca-se pela criatividade, facilidade de aprendizado
            e vontade constante de adquirir novos conhecimentos,
            principalmente nas áreas digitais e de comunicação.

            Busca oportunidades que permitam evoluir
            profissionalmente, desenvolver novas habilidades
            e participar de projetos que envolvam criatividade,
            tecnologia e crescimento.
        </div>
        """, unsafe_allow_html=True)

# WHATSAPP
st.markdown(f"""
    <div style="text-align: center; margin-top: 20px;">
        <a href="https://wa.me/5581999999999" target="_blank">
            <img src="data:image/png;base64,{zap_base64}" width="100">
        </a>
    </div>
""", unsafe_allow_html=True)
