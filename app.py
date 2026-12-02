import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SEC PO-III Quiz",
    page_icon="🍪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Streamlit chrome hide karo
st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: none;}
</style>
""", unsafe_allow_html=True)

with open("quiz.html", "r", encoding="utf-8") as f:
    quiz_html = f.read()

components.html(quiz_html, height=2000, scrolling=True)
