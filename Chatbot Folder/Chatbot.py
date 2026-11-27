import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=api_key
)

message_history = [system_message := SystemMessage(content="You are a helpful Assistant.")]

print("Welcome to My First AI Chatbot!")
print("Type 'exit' to stop.")


while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    message_history.append(HumanMessage(content=user_input))
    response = llm.invoke(message_history)
    message_history.append(response)
    print("Bot:", response.content)