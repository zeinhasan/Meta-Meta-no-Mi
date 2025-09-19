from config import model

def should_continue(state):
    """Determines whether to continue with tool calls or end the cycle."""
    print("\n=== NODE: Deciding next step... ===")
    last_message = state['messages'][-1]
    if not last_message.tool_calls:
        print("DECISION: End of execution.")
        return "end"
    else:
        tool_names = [tc['name'] for tc in last_message.tool_calls]
        print(f"DECISION: Continue to call tool(s): {tool_names}")
        return "continue"

def call_model(state):
    """Calls the LLM to generate a response or decide on a tool call."""
    print("\n=== NODE: Calling model... ===")
    messages = state['messages']
    print(f"Invoking model with {len(messages)} messages.")
    response = model.invoke(messages)
    
    if response.tool_calls:
        tool_name = response.tool_calls[0]['name']
        tool_args = response.tool_calls[0]['args']
        print(f"Model response: Requested to call tool '{tool_name}' with args {tool_args}")
    else:
        print("Model response: Provided a final answer.")
        
    return {"messages": [response]}