from langchain_ollama import ChatOllama
llm = ChatOllama(model= "llama3")
print("chat started(type exit to stop)\n")
while True:
    msg = input("you: ")
    if msg.lower() == "exit":
        break
    try:
        res = llm.invoke(msg)
        print("AI:", res.content)
    except Exception as e:
        print("Error:", e)