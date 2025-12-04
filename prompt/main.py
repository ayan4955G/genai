# AIzaSyAa9-0Bbs4Hel0FoUXHACTwcrUKkzOl1ZA

#zero shot prompting 

from openai import OpenAI



client = OpenAI(
    api_key="AIzaSyAa9-0Bbs4Hel0FoUXHACTwcrUKkzOl1ZA",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {
            "role": "user",
            "content": "Explain to me how AI works"
        }
    ]
)

print(response.choices[0].message)