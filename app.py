import os
import tempfile
import streamlit as st
from rag_engine import process_pdf, ask_question

st.set_page_config(page_title="دستیار مطالعه PDF", page_icon="📚")
st.title("📚 دستیار هوشمند مطالعه اسناد")

uploaded_file = st.file_uploader(
    "فایل PDF جزوه یا مقاله خود را آپلود کنید:", type="pdf"
)

if uploaded_file is not None:
    if (
        "last_uploaded" not in st.session_state
        or st.session_state.last_uploaded != uploaded_file.name
    ):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.getvalue())
            tmp_path = tmp.name

        with st.spinner("در حال پردازش و یادگیری محتوای فایل..."):
            st.session_state.retriever = process_pdf(tmp_path)
            st.session_state.last_uploaded = uploaded_file.name
        os.remove(tmp_path)

    st.success("فایل آماده است! سوال خود را بپرسید.")

    user_question = st.text_input("سوال شما از متن فایل:")
    if user_question:
        with st.spinner("در حال جستجو و نوشتن پاسخ..."):
            answer = ask_question(st.session_state.retriever, user_question)
            st.markdown("### پاسخ:")
            st.write(answer)
