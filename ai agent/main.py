from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    model = ChatGroq(temperature=0,
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.1-8b-instant"  
    )
                       
    tools=[]
    agent_executor = create_react_agent(model,tools)

    print("welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("you can ask me to perform calculations or chat with me.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input == "quit":
            break

        print("\nAssistant:", end="")
        for chunk in agent_executor.stream(
            {"messages":[HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk ["agent"]:
                for message in chunk ["agent"]["messages"]:
                    print(message.content,end="")
            print()

if __name__  =="__main__":
    main()