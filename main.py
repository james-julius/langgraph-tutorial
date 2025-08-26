from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver
from state import State
from nodes.chatbot import chatbot
from utils import display_graph_diagram
from tools import all_tools

memory = InMemorySaver()

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools=all_tools))

graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

# Any time a tool is called, we return to the chatbot to decide the next step
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")

graph = graph_builder.compile(checkpointer=memory)

# Display the graph diagram (set export_png=True to save and open PNG file)
display_graph_diagram(graph, export_png=False)

def stream_graph_updates(user_input: str):
    for event in graph.stream(
        { "messages": [{"role": "user", "content": user_input}]},
        config = {"configurable": {"thread_id": "1"}},
        stream_mode="values"
    ):
        print("Assistant:", event["messages"][-1].content)


while True:
    user_input = input("User: ")
    try:
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        stream_graph_updates(user_input)
    except Exception as e:
        user_input = "WHat do you know about LangGraph?"
        print("User: " + user_input)
        stream_graph_updates(user_input)
        break