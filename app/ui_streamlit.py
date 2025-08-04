import streamlit as st
from agent.agent import answer_question
from agent.embedder import build_index
import os

st.set_page_config(page_title="PDF Question Answering Agent", layout="wide")
st.title(" QA Agent")

uploaded_file = st.file_uploader("Завантаж PDF", type="pdf")

if uploaded_file:
    os.makedirs("data", exist_ok=True)
    with open("data/example.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
    build_index("data/example.pdf")
    st.success(" PDF завантажено та проіндексовано!")

    query = st.text_input("Постав своє питання:")
    if query:
        with st.spinner("В пошуку відповіді..."):
            try:
                answer = answer_question(query)
                st.markdown("### Відповідь:")
                st.write(answer)
            except Exception as e:
                st.error(f"Помилка: {e}")