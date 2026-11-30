import ollama

def ceo_agent(task):
    print(f"\n--- CEO (llama3.1) thinking about: {task} ---")
    response = ollama.chat(model='llama3.1', messages=[
        {'role': 'system', 'content': 'You are a ruthless, smart CEO. You make clear decisions, give business plans, and never waste words.'},
        {'role': 'user', 'content': task}
    ])
    print(response['message']['content'])
    return response['message']['content']

if __name__ == "__main__":
    while True:
        task = input("\nGive CEO a task (or type exit): ")
        if task.lower() == "exit":
            break
        ceo_agent(task)