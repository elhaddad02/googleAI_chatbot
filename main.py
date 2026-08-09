import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


def chatbot(prompt):
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )
    return response.text


if __name__ == "__main__":
    print("AI Chatbot (type 'exit' to stop)")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        try:
            response = chatbot(user_input)
            print("Bot:", response)
        except Exception as e:
            print("Error:", e)