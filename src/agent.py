from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from dotenv import load_dotenv
from tools import calculator
import os

load_dotenv()
MODEL = os.getenv("OPENROUTER_MODEL_NAME") or "google/gemma-3-27b-it:free"

def get_agent():
    llm = ChatOpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        model= MODEL,
        base_url="https://openrouter.ai/api/v1",
    )
        
    agent = create_agent(
        model=llm,
        tools=[calculator],
        system_prompt="""
            You are a helpful assistant, you must help the user with different topics. 
            You have acess to a 'calculator' tool, if the topic is a math question, use the calculator tool to answer."
            Always reply in the same language used by the user.
         """,
    )

    return agent

