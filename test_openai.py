import openai

import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Hi, who are you?"}],
        max_tokens=100,
        temperature=0.7
    )
    print("✅ SkinMate says:")
    print(response.choices[0].message.content)

except Exception as e:
    print("❌ Error:", str(e))
