from agent.embedder import get_relevant_chunks
from openai import OpenAI

client = OpenAI(api_key="your AI API_KEY")
#client = OpenAI()

def answer_question(question: str):
    chunks = get_relevant_chunks(question)
    context = "\n\n".join(chunks)
    prompt = f"Відповідай на питання на основі контексту:\n\n{context}\n\nПитання: {question}"

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()