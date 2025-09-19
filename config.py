import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from the .env file
load_dotenv()

# --- Central Configuration ---
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables.")

TOOL_DIR = "tools" 

# --- LLM Model Configuration ---

def get_model_with_tools():
    """Initializes the Gemini model and binds it with all available tools."""
    print("--- CONFIG: Initializing model and binding tools ---")
    from utils import get_all_tools 
    all_tools = get_all_tools()
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-pro",
        temperature=0,
        google_api_key=GOOGLE_API_KEY
    )
    print(f"Model is being bound with the following tools: {[tool.name for tool in all_tools]}")
    return llm.bind_tools(all_tools)

# Initialize the main model to be used across the application.
model = get_model_with_tools()
print("--- CONFIG: Model is ready ---")