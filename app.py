import streamlit as st
import json
import os

from crawler.crawler import crawl_website
from kb.build_kb import build_knowledge_base
from rag.qa_chain import RAGChatbot

st.set_page_config(page_title="RAG Website Chatbot", layout="wide")
st.title("🔍 RAG-Based Website Chatbot")

# Session state
if "kb_ready" not in st.session_state:
    st.session_state.kb_ready = False

if "chatbot" not in st.session_state:
    st.session_state.chatbot = None


# ---------------- URL INPUT ----------------
url = st.text_input("Enter Website URL", placeholder="https://www.example.com")


# ---------------- BUILD KB ----------------
if st.button("Crawl & Build Knowledge Base"):
    if not url:
        st.warning("Please enter a valid URL")
    else:
        with st.spinner("Crawling website..."):
            pages = crawl_website(url, max_depth=2, max_pages=40)

            os.makedirs("data", exist_ok=True)
            with open("data/raw_pages.json", "w", encoding="utf-8") as f:
                json.dump(pages, f, indent=2, ensure_ascii=False)

        with st.spinner("Building knowledge base..."):
            build_knowledge_base()

        st.session_state.kb_ready = True
        st.session_state.chatbot = RAGChatbot()
        st.success("Knowledge base ready! You can start chatting 🎉")


# ---------------- CHAT UI ----------------
if st.session_state.kb_ready:
    st.subheader("💬 Ask Questions About the Website")

    user_question = st.text_input("Your question")

    if st.button("Ask"):
        if user_question:
            with st.spinner("Thinking..."):
                answer = st.session_state.chatbot.ask(user_question)
            st.markdown("### 🤖 Answer")
            st.write(answer)
        else:
            st.warning("Please enter a question")
