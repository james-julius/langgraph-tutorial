from langchain.chat_models import init_chat_model
from state import State
from config import OPENAI_API_KEY
import os
from tools import all_tools

os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY

llm = init_chat_model("openai:gpt-4o-mini")
llm_with_tools = llm.bind_tools(all_tools)


def chatbot(state: State) -> State:
    return {"messages": [llm_with_tools.invoke(state["messages"])]}