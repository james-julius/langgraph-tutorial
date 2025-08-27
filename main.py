from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver
from nodes.chatbot import chatbot
from utils import display_graph_diagram
from tools import all_tools
from typing import TypedDict, Annotated
from langgraph.types import Command
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list, add_messages]
    name: str
    birthday: str
    favourite_food: str


graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
tool_node = ToolNode(tools=all_tools)
graph_builder.add_node("tools", tool_node)

graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

# Any time a tool is called, we return to the chatbot to decide the next step
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")

memory = InMemorySaver()
graph = graph_builder.compile(checkpointer=memory)

# Display the graph diagram (set export_png=True to save and open PNG file)
display_graph_diagram(graph, export_png=False)

user_input = (
    "Can you look up when LangGraph was released? "
    "When you have the answer, use the human_assistance tool for review."
)
config = {"configurable": {"thread_id": "1"}}

# Ask LLM to look up when LangGraph was released
events = graph.stream(
    {"messages": [{"role": "user", "content": user_input}]},
    config,
    stream_mode="values",
)
def log_events(events):
    for event in events:
        if "messages" in event:
            event["messages"][-1].pretty_print()

        print("========= Snapshot ==========")
        snapshot = graph.get_state(config)
        print({k: v for k, v in snapshot.values.items() if k in ("name", "birthday")})

log_events(events)

# Provide human assistance to the LLM
human_command = Command(
    resume={
        "name": "LangGraph",
        "birthday": "Jan 17, 2024",
    },
)
events = graph.stream(human_command, config, stream_mode="values")
log_events(events)
