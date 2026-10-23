from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, ChatMessage

modell = ChatOllama(
    model="gemma4",
    temperature=0
)

prompt_HumanMessage = [
    HumanMessage(
        content="What is 1+2?",
        name="lance"
    )
]

prompt_AImessage = [
    AIMessage(
        content="what is zaba?!",
        name="lance"
    )
]

prompt_SystemMessage = [
    SystemMessage(
        content="You are a helpful assistant.",
        name = "lance"
    )
]

# prompt_ChatMessage = [
#     ChatMessage(
#         content="you are not beatufule.",
#         name="lance"
#     )
# ]

message = ChatMessage(
    content="you are not beautiful.",
    name="lance",
    role="assistant"
)

print(message)

#this prompte human message
response_1 = modell.invoke(prompt_HumanMessage)
#this prompte prompt_AImessage
response3 = modell.invoke(prompt_AImessage)
#this prompte prompt_SystemMessage
response4 = modell.invoke(prompt_SystemMessage)
#this prompte ChatMessage
response5 = modell.invoke(prompt_ChatMessage)



print(response_1.content)
print(response_2.content)
print(response_3.content)
print(response_4.content)
print(response_5.content)

def main():
    print("Hello from langchain-academy!")
    
    



if __name__ == "__main__":
    main()
