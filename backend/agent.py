from typing import Annotated, TypedDict, List

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools import get_time, calculate
from memory import load_messages, save_exchange
from config import GROQ_API_KEY, GROQ_MODEL, HISTORY_LIMIT


# Initialize Groq LLM
llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model=GROQ_MODEL,
    temperature=0
)

tools = [get_time, calculate]

llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = (
    "You are a helpful assistant. Use the get_time tool for the current date or time "
    "and the calculate tool for arithmetic."
)


# Define state
class AgentState(TypedDict):
    session_id: str
    messages: Annotated[List[BaseMessage], add_messages]  # append, do not overwrite


# Agent node
def agent_node(state: AgentState):

    # the system prompt is added on every call and is not saved in the history
    response = llm_with_tools.invoke(
        [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
    )

    return {"messages": [response]}


# Create graph
graph = StateGraph(AgentState)

# Add nodes
graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode(tools))

# The graph begins at the agent node
graph.add_edge(START, "agent")

# Run requested tools, then return to the agent; otherwise end
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")

# Compile graph
agent_executor = graph.compile()


# Run agent function
def run_agent(session_id: str, message: str):

    history = load_messages(session_id, HISTORY_LIMIT)

    messages = []

    for msg in history:

        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))

        else:
            messages.append(AIMessage(content=msg["content"]))

    # add new message
    messages.append(HumanMessage(content=message))

    # recursion_limit stops a model that keeps calling tools forever
    result = agent_executor.invoke(
        {"session_id": session_id, "messages": messages},
        config={"recursion_limit": 10},
    )

    response = result["messages"][-1].content

    # save to postgres
    save_exchange(session_id, message, response)

    return response
