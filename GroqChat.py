# pip install groq
from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

resp = client.chat.completions.create(
#model="deepseek-r1-distill-llama-70b",
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "Think step-by-step and provide a concise final answer."},
        {"role": "user", "content": "Prove that the sum of two even numbers is even."},
    ],
    temperature=0.2,
)
print(resp.choices[0].message.content)