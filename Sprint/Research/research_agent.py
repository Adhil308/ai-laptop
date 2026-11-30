import ollama
def research_agent(task):
    print(f"\n--- Research (mistral) researching: {task} ---")
    response = ollama.chat(model='mistral', messages=[
        {'role': 'system', 'content': 'You are a deep researcher. Find facts, competitors, prices, risks. Be specific with numbers.'},
        {'role': 'user', 'content': task}
    ])
    print(response['message']['content'])
    return response['message']['content']

if __name__ == "__main__":
    while True:
        task = input("\nGive Research a task (or exit): ")
        if task.lower() == "exit": break
        research_agent(task)
