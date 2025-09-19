from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage
import operator

class AgentState(TypedDict):
    """Represents the state of our agent."""
    messages: Annotated[List[BaseMessage], operator.add]