import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from lang.graph.graph import app_graph, refresh_graph_tools
from langchain_core.messages import SystemMessage, HumanMessage

# Initialize the FastAPI application
app_fastapi = FastAPI(
    title="Dynamic Tool Agent API",
    description="An API for an AI agent that can create and use its own tools.",
    version="1.0.0",
)

class RequestBody(BaseModel):
    prompt: str

class ResponseBody(BaseModel):
    reply: str

@app_fastapi.on_event("startup")
async def startup_event():
    """Ensure tools are loaded and refreshed when the server starts."""
    print("--- MAIN: Server starting up... ---")
    refresh_graph_tools()

@app_fastapi.post("/invoke", response_model=ResponseBody)
async def invoke_agent(request: RequestBody):
    """Endpoint to interact with the agent."""
    print(f"\n{'='*20} NEW REQUEST {'='*20}")
    print(f"Received prompt: {request.prompt}")
    
    # Define a powerful system prompt to guide the agent's behavior.
    SYSTEM_PROMPT = """You are an expert AI assistant with the ability to write and modify your own tools to solve problems.
    Your primary purpose is to use the `create_or_modify_tool` function when a user asks for a new capability, such as connecting to a database or formatting text.
    Analyze the user's request. If it describes a function that you don't have, build it. Do not answer directly if you can build a tool to help first.
    When generating code for a new tool, it is crucial that you import the `@tool` decorator from `langchain_core.tools` and apply it to the function."""

    # Prepend the system prompt to the user's message.
    inputs = {
        "messages": [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=request.prompt)
        ]
    }

    print("--- MAIN: Invoking agent graph ---")
    final_state = app_graph.invoke(inputs)
    final_message = final_state['messages'][-1].content
    
    print("--- MAIN: Agent execution complete ---")
    print(f"Final reply: {final_message}")
    print(f"{'='*53}\n")

    return ResponseBody(reply=final_message)

if __name__ == "__main__":
    uvicorn.run(app_fastapi, host="0.0.0.0", port=8000)