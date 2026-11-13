
from langchain_core.messages import HumanMessage

from breakpoints import graph


# ------------------------------------------
# 1. Initial input
# ------------------------------------------

initial_input = {
    "messages": [
        HumanMessage(content="Please multiply 3 and 2.")
    ]
}

thread = {
    "configurable": {
        "thread_id": "1"
    }
}


# ------------------------------------------
# 2. Run until the breakpoint
# ------------------------------------------

print("\n--- First execution ---")

for event in graph.stream(
    initial_input,
    thread,
    stream_mode="values"
):
    event["messages"][-1].pretty_print()


# ------------------------------------------
# 3. Inspect graph state
# ------------------------------------------

state = graph.get_state(thread)

print("\nNext node:", state.next)


# ------------------------------------------
# 4. Human approval
# ------------------------------------------

user_approval = input(
    "\nDo you want to call the tool? (yes/no): "
)

if user_approval.lower() == "yes":

    print("\n--- Resuming graph ---")

    for event in graph.stream(
        None,
        thread,
        stream_mode="values"
    ):
        event["messages"][-1].pretty_print()

else:
    print("User chose not to call the tool.")
