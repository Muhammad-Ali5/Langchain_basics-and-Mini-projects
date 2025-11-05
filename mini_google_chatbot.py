import google.generativeai as genai

# 🗝️ Replace this with your real API key from Google AI Studio
GOOGLE_API_KEY = "AIzaSyCGTjtpNhMMXe7M........"

# Configure the Gemini model
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel(model_name="models/gemini-pro")

# Function to chat``
def chat_with_gemini(prompt):
    response = model.generate_content(prompt)
    return response.text

# Chat loop
if __name__ == "__main__":
    print("Gemini ChatBot Started 🧠💬 (Type 'exit' or 'quit' to stop)\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Gemini: Goodbye sweetheart! 👋💖")
            break
        reply = chat_with_gemini(user_input)
        print("Gemini:", reply)
