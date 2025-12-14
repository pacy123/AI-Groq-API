from groq import Groq
import os, sys
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with client.chat.completions.create(
    #model="deepseek-r1-distill-llama-70b",
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Factor x^2 - 5x + 6 with steps"}],
    temperature=0.2,
    stream=True,
) as stream:
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            sys.stdout.write(delta.content)