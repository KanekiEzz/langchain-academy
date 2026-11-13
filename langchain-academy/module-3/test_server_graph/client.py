
import asyncio

from langgraph_sdk import get_client
from langchain_core.messages import HumanMessage


async def main():

    # Connect to LangGraph Server
    client = get_client(
        url="http://127.0.0.1:2024"
    )

    # Create a new thread
    thread = await client.threads.create()

    thread_id = thread["thread_id"]

    print("Thread ID:", thread_id)

    # ------------------------------------------
    # 1. First run: stop before the tools node
    # ------------------------------------------

    initial_input = {
        "messages": [
            {
                "role": "user",
                "content": "Multiply 2 and 3."
            }
        ]
    }

    async for chunk in client.runs.stream(
        thread_id,
        assistant_id="agent",
        input=initial_input,
        stream_mode="values",
        interrupt_before=["tools"],
    ):
        print(f"Event: {chunk.event}")

        messages = chunk.data.get("messages", [])

        if messages:
            print(messages[-1])

        print("-" * 50)

    # ------------------------------------------
    # 2. Ask for human approval
    # ------------------------------------------

    user_approval = input(
        "Do you want to call the tool? (yes/no): "
    )

    if user_approval.lower() == "yes":

        # Resume the graph from the breakpoint
        async for chunk in client.runs.stream(
            thread_id,
            assistant_id="agent",
            input=None,
            stream_mode="values",
        ):
            print(f"Event: {chunk.event}")

            messages = chunk.data.get("messages", [])

            if messages:
                print(messages[-1])

            print("-" * 50)

    else:
        print("User chose not to call the tool.")


if __name__ == "__main__":
    asyncio.run(main())
