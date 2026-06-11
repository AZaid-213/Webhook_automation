from groq import Groq

client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

def analyze_lead(name, email, address):

    prompt = f"""
You are a business AI assistant.

Analyze this lead:

Name: {name}
Email: {email}
Address: {address}

Return:
- Lead Quality (Low/Medium/High)
- Intent
- Short Summary
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content