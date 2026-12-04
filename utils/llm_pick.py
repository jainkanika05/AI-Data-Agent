from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def pick_llm(level:str):
    """
    Function to pick the appropriate LLM based on the level of complexity required."""
    if level.lower() == "low":
        return ChatOpenAI(model="gpt-5.6-luna", temperature=0.7, reasoning_effort="none")
    elif level.lower() == "medium":
        return ChatOpenAI(model="gpt-5.6-terra", temperature=0.5, reasoning_effort="none")
    elif level.lower() == "high":
        return ChatOpenAI(model="gpt-5.6-sol", temperature=0.3, reasoning_effort="none")
    else:
        raise ValueError("Invalid level specified. Please choose from 'low', 'medium', or 'high'.")


