from langchain_core.messages import HumanMessage
from graph import graph

print("=" * 60)
print("Crime Intelligence Assistant")
print("=" * 60)

while True:

    question = input("\n👮 Officer: ")

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        }
    )

    print("\n🤖 Assistant:\n")

    print(result["messages"][-1].content)