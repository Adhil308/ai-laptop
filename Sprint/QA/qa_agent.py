import ollama
def qa_agent(plan):
    print(f"\n--- QA (qwen) checking plan ---")
    response = ollama.chat(model='qwen2.5:3b', messages=[
        {'role': 'system', 'content': 'You are QA. Find holes, risks, unrealistic numbers. Be harsh but helpful.'},
        {'role': 'user', 'content': f"Check this plan for flaws: {plan}"}
    ])
    print(response['message']['content'])
    return response['message']['content']

if __name__ == "__main__":
    plan = input("Paste CEO plan to check: ")
    qa_agent(plan)
