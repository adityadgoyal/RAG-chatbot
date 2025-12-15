from rag.qa_chain import RAGChatbot

bot = RAGChatbot()

question = "What is this website about?"
answer = bot.ask(question)

print("Q:", question)
print("A:", answer)
