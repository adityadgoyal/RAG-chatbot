from dotenv import load_dotenv
from langchain_groq import ChatGroq
from rag.retriever import Retriever

load_dotenv()


class RAGChatbot:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0
        )

    def ask(self, question):
        docs = self.retriever.retrieve(question, top_k=9)

        context = "\n\n".join(
            f"Source: {d['source']}\n{d['text']}"
            for d in docs
        )

        prompt = f"""
You are a helpful assistant answering questions about a website.

Use ONLY the context below to answer.
The website may describe services using words like:
"offerings", "products", "solutions", or "what we do".

If the answer cannot be inferred from the context, say:
"I don't know based on the website content."

Context:
{context}

Question:
{question}
"""

        response = self.llm.invoke(prompt)
        return response.content
