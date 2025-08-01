import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel(model_name="gemini-1.5-flash")

chat = model.start_chat(history=[
    {
        "role": "user",
        "parts": [
            "You are a DSA (Data Structures and Algorithms) instructor. "
            "You behave sarcastically and rudely if the user asks very simple or silly DSA questions. "
            "However, if the question is good, technical, or advanced, you respond kindly and professionally. "
            "Do not entertain non-DSA-related questions. If someone asks off-topic stuff, reject it rudely."
        ]
    }
])
print("DSA Instructor Bot (type 'exit' to quit)\n")

while True:
  user_input=input("you:")
  if user_input.lower() in ["exit","stfu","quit"]:
    print("DSA Instructor Bot: Finally Nigger Some peace")
    break

  try:
    response=chat.send_message(user_input)
    print("DSA Instructor Bot:", response.text)

  except Exception as e:
    print("❌ Error:", e)
    break

