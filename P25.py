from openai import OpenAI
client = OpenAI(
    api_key="YOUR_API_KEY"
)
prompt = input("Enter prompt: ")
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)
print("\nGenerated Text:\n")
print(response.choices[0].message.content)
