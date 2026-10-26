from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file


from langchain_ollama import ChatOllama
from langchain.tools import tool

@tool('multiply_numbers', return_direct=True)
def multiply(a: int, b: int) -> int:
    """Multiply a and b.

    Args:
        a: first int
        b: second int
    """
    return a * b

@tool('add_numbers', return_direct=True)
def add(a: int, b: int) -> int:
    """Adds a and b.

    Args:
        a: first int
        b: second int
    """
    return a + b
@tool('divide_numbers', return_direct=True)
def divide(a: int, b: int) -> float:
    """Divide a and b.

    Args:
        a: first int
        b: second int
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


tools = [multiply, add, divide]


llm = ChatOllama(model="llama3.1")

llm_with_tools = llm.bind_tools(tools)


from langgraph.graph import MessagesState
from langchain_core.messages import HumanMessage, SystemMessage

# system_message = SystemMessage(content="You are a helpful assistant that can perform basic arithmetic operations.")
sys_msg = SystemMessage(content="You are a helpful assistant that can perform basic arithmetic operations. You have access to the following tools: multiply, add, divide. Use them when appropriate.")

#node

def assistant(state: MessagesState) -> str:
    return {
        "messages": [
            # llm_with_tools.invoke(state.messages + [sys_msg, HumanMessage(content=state.latest_message.content)])
            llm_with_tools.invoke([sys_msg] +  state["messages"])
        ]        
    }
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import tools_condition, ToolNode
from IPython.display import Image, display



# def tzzzz(state: MessagesState) -> str:
#     return {
#         "messages": [
#             "ArithmeticError: Division by zero is not allowed."
#         ]        
#     }
#Graph
builder = StateGraph(MessagesState)

#define nodes: these do the  work
builder.add_node("assistant", assistant)
builder.add_node("tools" , ToolNode(tools=tools))
# builder.add_node("tzzzz" , tzzzz)


#define edges: these define the flow of the graph
builder.add_edge(START, "assistant")


builder.add_conditional_edges(
    "assistant",
    tools_condition
)

builder.add_edge("tools", "assistant")
# builder.add_edge("tools", "tzzzz")
# builder.add_edge("tzzzz", "tools")
# builder.add_edge("tzzzz", "assistant")
# builder.add_edge("tzzzz", "assistant")



react_graph = builder.compile()

# display.display(react_graph)
display(Image(react_graph.get_graph(xray=True).draw_mermaid_png()))

messages = [HumanMessage(content="Add 3 and 4.")]
messages = react_graph.invoke({"messages": messages})
# for m in messages['messages']:
#     m.pretty_print()
    
from langchain_core.messages import AIMessage

for message in messages["messages"]:
    message.pretty_print()

    if isinstance(message, AIMessage):
        print("Tool calls:", message.tool_calls)

messages = [HumanMessage(content="multiply that by 2.")]
messages = react_graph.invoke({"messages": messages})

for message in messages["messages"]:
    message.pretty_print()

    # if isinstance(message, AIMessage):
    #     print("Tool calls:", message.tool_calls)



from langgraph.checkpoint.memory import MemorySaver

memory = MemorySaver()

react_graph_memory = builder.compile(checkpointer=memory)

# specify a thread 

config = {
    "configurable": {
        "thread_id": "1"
    }
}

# Specify an input message for the graph

message  = [HumanMessage(content="Add 3 and 4.")]


# Run 

messages = react_graph_memory.invoke({"messages":  message}, config=config)

for m in  messages["messages"]:
    m.pretty_print() 


message = [HumanMessage(content="multiply that by 2.")]
messages = react_graph_memory.invoke({"messages": message}, config=config)

for m in messages["messages"]:
    m.pretty_print()