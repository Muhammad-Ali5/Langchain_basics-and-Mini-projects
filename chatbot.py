from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import time
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

load_dotenv()

# Use gemini-pro instead of gemini-1.5-pro (which has stricter limits)
model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.7,
    convert_system_message_to_human=True
)

chat_history = [
    SystemMessage(content="You are a helpful AI assistant."),
]

while True:
    try:
        user_input = input("You: ")
        chat_history.append(HumanMessage(content = user_input))
        if user_input.lower() in ['exit', 'quit', 'bye']:
            break
            
        result = model.invoke("\n".join(chat_history))
        chat_history.append(AIMessage(content = result.content))
        print("AI:", result.content)
        
    except Exception as e:
        print(f"Error: {str(e)}")
        print("Waiting 10 seconds before retrying...")
        time.sleep(10)  # Add delay between requests

print(chat_history)