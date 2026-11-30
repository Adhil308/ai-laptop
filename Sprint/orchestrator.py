import ollama

def run_agent(model, system, task):
    r = ollama.chat(model=model, messages=[
        {'role': 'system', 'content': system},
        {'role': 'user', 'content': task}
    ])
    return r['message']['content']

goal = input("What is the business goal? ")

print("\n===== STEP 1: CEO PLANS =====")
ceo_plan = run_agent('llama3.1', 'You are a smart CEO. Make a clear business plan.', goal)
print(ceo_plan)

print("\n===== STEP 2: RESEARCH CHECKS =====")
research = run_agent('mistral', 'You are a researcher. Find real prices, competitors, risks for this plan.', ceo_plan)
print(research)

print("\n===== STEP 3: QA CRITIQUES =====")
qa = run_agent('qwen2.5:3b', 'You are QA. Find 3 fatal flaws and how to fix them. Be harsh.', f"Plan: {ceo_plan}\nResearch: {research}")
print(qa)

print("\n===== DONE: CEO + RESEARCH + QA finished =====")