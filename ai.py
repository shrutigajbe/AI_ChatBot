# ============================================================
# AI Chatbot with Groq, OpenAI, and Tavily (LangChain + LangGraph v1.0)
# ============================================================

from dotenv import load_dotenv
import os

# Step 0: Load environment variables
load_dotenv()

# Step 1: Setup API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Step 2: Import LLMs and Search Tool
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

# Step 3: Import Agent Builder
from langgraph.prebuilt import create_react_agent

system_prompt = "You are a smart, friendly, and helpful AI chatbot."

# ============================================================
# Function to run AI Agent
# ============================================================

def get_response_from_ai_agent(llm_id, query, allow_search, provider):
    # Choose model provider
    if provider == "Groq":
        llm = ChatGroq(model=llm_id, api_key=GROQ_API_KEY)
    elif provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id, api_key=OPENAI_API_KEY)
    else:
        raise ValueError("Invalid provider. Use 'Groq' or 'OpenAI'.")

    # Enable Tavily Search if allowed
    tools = [TavilySearch(max_results=2, api_key=TAVILY_API_KEY)] if allow_search else []

    # Create ReAct Agent
    agent = create_react_agent(model=llm, tools=tools)

    # Agent State (System + User)
    state = {
        "messages": [
            ("system", system_prompt),
            ("user", query)
        ]
    }

    print("\n🔍 Thinking...\n")
    result = agent.invoke(state)

    # Extract and Return Response
    response_text = result["messages"][-1].content
    print("🤖 AI Response:\n")
    print(response_text)
    return response_text  
