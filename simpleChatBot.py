import google.generativeai as genai 
import os
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
# .configure() is a function provided by the google.generativeai library.

# It is used to set the API key that allows you to authenticate with Google's Gemini API.

# Internally, this function stores your API key so all future requests to the API can include it automatically.

model= genai.GenerativeModel(model_name="gemini-1.5-flash")

chat=model.start_chat(history=[])

print("💬 Gemini Chatbot (type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("👋 Exiting chat.")
        break

    try:
        response = chat.send_message(user_input)
        print("Gemini:", response.text)
    except Exception as e:
        print("❌ Error:", e)
        break