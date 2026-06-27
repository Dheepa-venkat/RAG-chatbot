import streamlit as st
import requests

BACKEND = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="RAG Website Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------

st.markdown("""
<style>

.main{
    background:#f5f7fb;
}

.title{
    font-size:42px;
    font-weight:bold;
    color:#1f3c88;
}

.subtitle{
    color:gray;
    font-size:18px;
}

.user{
    background:#d8ecff;
    padding:12px;
    border-radius:15px;
    margin-bottom:10px;
}

.bot{
    background:#ffffff;
    padding:12px;
    border-radius:15px;
    margin-bottom:20px;
    border-left:6px solid #4CAF50;
}

.stButton>button{
    width:100%;
    border-radius:10px;
    height:45px;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Sidebar
# -------------------------

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.success("RAG Website Chatbot")

    st.write("---")

    st.markdown("""
### Features

✅ Website Scraping

✅ Recursive Crawling

✅ Text Chunking

✅ Embeddings

✅ FAISS Vector Search

✅ Gemini AI

✅ Retrieval-Augmented Generation

""")

    st.write("---")

    st.info("""
Built using

- FastAPI
- Streamlit
- Sentence Transformers
- FAISS
- Gemini API
""")

# -------------------------
# Title
# -------------------------

st.markdown("<div class='title'>🤖 RAG-Powered Website Chatbot</div>", unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Ask questions about any website using AI.</div>", unsafe_allow_html=True)

st.write("")

# -------------------------
# Session State
# -------------------------

if "messages" not in st.session_state:
    st.session_state.messages=[]

# -------------------------
# URL
# -------------------------

website = st.text_input(
    "🌐 Website URL",
    placeholder="https://example.com"
)

if st.button("📥 Ingest Website"):

    if website=="":

        st.warning("Enter website URL.")

    else:

        with st.spinner("Scraping website..."):

            response=requests.post(
                BACKEND+"/ingest",
                json={
                    "url":website
                }
            )

        if response.status_code==200:

            data=response.json()

            if "status" in data:

                st.success("Website Ready!")

            else:

                st.error(data["error"])

        else:

            st.error("Backend Error")

st.divider()

# -------------------------
# Question
# -------------------------

question=st.text_input(
    "💬 Ask anything",
    placeholder="Example: Who is the CEO?"
)

if st.button("🚀 Ask"):

    if question=="":

        st.warning("Enter a question.")

    else:

        with st.spinner("Thinking..."):

            response=requests.post(
                BACKEND+"/ask",
                json={
                    "question":question
                }
            )

        if response.status_code==200:

            data=response.json()

            if "answer" in data:

                answer=data["answer"]

                st.session_state.messages.append(
                    ("You",question)
                )

                st.session_state.messages.append(
                    ("Bot",answer)
                )

            else:

                st.error(data["error"])

        else:

            st.error("Backend Error")

# -------------------------
# Chat History
# -------------------------

st.write("")
st.subheader("💬 Conversation")

for sender,msg in st.session_state.messages:

    if sender=="You":

        st.markdown(
            f"<div class='user'><b>🧑 You</b><br>{msg}</div>",
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"<div class='bot'><b>🤖 AI</b><br>{msg}</div>",
            unsafe_allow_html=True
        )