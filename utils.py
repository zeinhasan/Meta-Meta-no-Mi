import os
import importlib.util
import inspect
from typing import List
from langchain_core.tools import tool, BaseTool
from config import TOOL_DIR

# --- Bootstrap Tools ---

@tool
def list_tools() -> str:
    """Lists all available Python tool files in the 'tools' directory."""
    if not os.path.exists(TOOL_DIR):
        return f"Tool directory '{TOOL_DIR}' does not exist."
    files = [f for f in os.listdir(TOOL_DIR) if f.endswith('.py') and f != '__init__.py']
    if not files:
        return "No custom tools found in the 'tools' directory."
    return f"Available tool files: {files}"

@tool
def read_tool_code(filename: str) -> str:
    """Reads and returns the source code of a specific tool file."""
    filepath = os.path.join(TOOL_DIR, filename)
    if not os.path.exists(filepath):
        return f"Error: Tool file '{filename}' not found."
    with open(filepath, 'r') as f:
        return f.read()

@tool
def create_or_modify_tool(filename: str, code: str) -> str:
    """Creates a new Python tool file or overwrites an existing one."""
    if not filename.endswith('.py'):
        return "Error: Filename must end with .py"

    filepath = os.path.join(TOOL_DIR, filename)
    print(f"--- UTIL: Attempting to write tool file to: {filepath} ---")
    try:
        os.makedirs(TOOL_DIR, exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(code)
        print(f"--- UTIL: Successfully wrote tool file: {filename} ---")
        return f"Tool '{filename}' was created/modified successfully."
    except Exception as e:
        print(f"--- UTIL: Failed to write tool file. Reason: {e} ---")
        return f"Error writing tool file: {e}"


# --- Dynamic Tool Loading ---
def get_all_tools() -> List[BaseTool]:
    """Loads all tools: the static bootstrap tools and the dynamic ones."""
    bootstrap_tools = [list_tools, read_tool_code, create_or_modify_tool]
    dynamic_tools = []
    
    print("--- UTIL: Searching for dynamic tools... ---")
    if not os.path.exists(TOOL_DIR):
        print("--- UTIL: Tools directory not found. No dynamic tools loaded. ---")
        # This return statement is crucial for when the 'tools' directory doesn't exist.
        return bootstrap_tools

    for filename in os.listdir(TOOL_DIR):
        if filename.endswith('.py') and not filename.startswith('__'):
            print(f"  > Found potential tool module: {filename}")
            filepath = os.path.join(TOOL_DIR, filename)
            
            spec = importlib.util.spec_from_file_location(filename[:-3], filepath)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                
                for name, func in inspect.getmembers(module):
                    if isinstance(func, BaseTool):
                        print(f"    - Loading tool '{func.name}' from {filename}")
                        dynamic_tools.append(func)

    print(f"--- UTIL: Loaded {len(dynamic_tools)} dynamic tools. ---")
    # This final return statement ensures a list is always returned.
    return bootstrap_tools + dynamic_tools