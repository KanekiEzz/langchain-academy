
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import MessagesState, START, StateGraph
from langgraph.prebuilt import tools_condition, ToolNode


# --------------------------------------------------
# 1. Tools
# --------------------------------------------------

def multiply(a: int, b: int) -> int:
    """Multiplies two integers."""
    return a * b


def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b


def divide(a: int, b: int) -> float:
    """Divides two integers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


tools = [multiply, add, divide]


# --------------------------------------------------
# 2. LLM
# --------------------------------------------------

llm = ChatOllama(model="llama3.1")
llm_with_tools = llm.bind_tools(tools)


# --------------------------------------------------
# 3. System message
# --------------------------------------------------

sys_msg = SystemMessage(
    content="You are a helpful assistant tasked with performing arithmetic on a set of inputs."
)


# --------------------------------------------------
# 4. Assistant node
# --------------------------------------------------

def assistant(state: MessagesState):
    response = llm_with_tools.invoke(
        [sys_msg] + state["messages"]
    )

    return {"messages": [response]}


# --------------------------------------------------
# 5. Build graph
# --------------------------------------------------

builder = StateGraph(MessagesState)

builder.add_node("assistant", assistant)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "assistant")

builder.add_conditional_edges(
    "assistant",
    tools_condition
)

builder.add_edge("tools", "assistant")


# --------------------------------------------------
# 6. Compile graph
# --------------------------------------------------

memory_saver = MemorySaver()

# Mthode 1 run in local_test.py 
# graph = builder.compile(
#     interrupt_before=["tools"],
#     checkpointer=memory_saver
# )


# Methode 2 run in client.py
graph = builder.compile()