import streamlit as st

# função da imagem
def mostrar_imagem_lula():
    url = "https://media.gazetadopovo.com.br/2022/06/08082525/lulalingua-960x540.jpg"
    st.image(url, caption="Faz o L 🦑", use_container_width=True)

st.title('Calculadora de Combustível 🤓 ')
st.subheader('-----------------Gasolina X Etanol-------------------')

# chama a imagem no topo
mostrar_imagem_lula()

gasolina = st.number_input('Digite o valor da Gasolina ⛽️', min_value=0.0)
etanol = st.number_input('Digite o valor do Etanol 🍃', min_value=0.0)

if gasolina > 0:
    resultado = etanol / gasolina
    if resultado < 0.70:
        msg = 'Abasteça com etanol, Zé 😎🙌🏻'
    else:
        msg = 'Abasteça com gasolina, Zé 😎🙌🏻'
else:
    st.warning('Digite um valor acima de 0')
    msg = None  # evita erro caso clique no botão

if st.button('Faz o L 🦑 (Calcular)'):
    if msg:
        st.info(msg)
    else:
        st.error('Preencha os valores corretamente!')
# crtl + s    salvar