from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from config import model
from utils import get_all_tools, create_or_modify_tool
from lang.state.state import AgentState
from lang.node.node import call_model, should_continue

# --- Graph Definition ---
print("--- GRAPH: Defining agent workflow ---")

# Initialize a ToolNode with the list of available tools.
# This node is a pre-built component that executes tools.
tool_node = ToolNode(get_all_tools())

# Define the state machine graph.
workflow = StateGraph(AgentState)

# Add the nodes to the graph. The "action" node is now the pre-built ToolNode.
workflow.add_node("agent", call_model)
workflow.add_node("action", tool_node)

# Set the entry point of the graph.
workflow.set_entry_point("agent")

# Add conditional edges that determine the flow.
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {"continue": "action", "end": END},
)

# Add a regular edge to loop back from action to agent.
workflow.add_edge("action", "agent")

# Compile the graph into a runnable application.
print("--- GRAPH: Compiling graph ---")
app_graph = workflow.compile()
print("--- GRAPH: Graph compiled successfully ---")

# --- Tool Refresh Mechanism ---

def refresh_graph_tools():
    """Refreshes the tools available to the model and the ToolNode."""
    print("--- GRAPH: Refreshing graph tools... ---")
    global model, tool_node
    all_tools = get_all_tools()
    
    model = model.bind_tools(all_tools)
    # Update the tools directly on the ToolNode instance.
    tool_node.tools = all_tools
    print("--- GRAPH: Graph tools have been refreshed. ---")

# Wrap the 'create_or_modify_tool' to trigger a refresh upon success.
original_create_tool_func = create_or_modify_tool.func
def create_and_refresh_wrapper(filename: str, code: str) -> str:
    result = original_create_tool_func(filename, code)
    if "successfully" in result:
        refresh_graph_tools()
    return result
create_or_modify_tool.func = create_and_refresh_wrapper