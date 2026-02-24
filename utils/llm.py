import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_llm():
    return ChatOpenAI(
        temperature=0,
        model="gpt-3.5-turbo"
    )

def generate_answer(llm, query, retrieved_docs):
    context = "\n\n".join([doc.page_content for doc in retrieved_docs])

    prompt = f"""
You are a domain-specific assistant.
Answer ONLY from the provided context.
If the answer is not in the context, say:
"I don't have enough information from the provided documents."

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)
    return response.content