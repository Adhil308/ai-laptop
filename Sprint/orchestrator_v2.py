import ollama, sqlite3
from core_system import init_db, create_task, complete_task, log

init_db()

def run_agent(model, system, task, project, agent_name):
    tid = create_task(project, agent_name, task)
    log(project, agent_name, "INFO", f"Starting task {tid}")
    r = ollama.chat(model=model, messages=[
        {'role': 'system', 'content': system},
        {'role': 'user', 'content': task}
    ])
    result = r['message']['content']
    complete_task(tid, result[:500])  # save first 500 chars as proof
    print(f"\n===== {agent_name} DONE (Task {tid} logged) =====\n{result}\n")
    return result

def need_approval(action):
    print(f"\n⚠️  APPROVAL REQUIRED (LEVEL 3): {action}")
    ans = input("Approve? Type YES to approve, anything else to block: ")
    if ans.strip().upper() == "YES":
        log("SYSTEM", "HUMAN", "APPROVED", action)
        return True
    else:
        log("SYSTEM", "HUMAN", "BLOCKED", action)
        print("❌ BLOCKED by human. Agent cannot proceed.")
        return False

# --- RUN ---
project = "DesertGold-TEST"
goal = input("Business goal? ")

ceo = run_agent('llama3.1', 'You are CEO. Make a clear plan.', goal, project, "CEO")
research = run_agent('mistral', 'You are Researcher. Find real prices, competitors, risks.', ceo, project, "RESEARCH")
qa = run_agent('qwen2.5:3b', 'You are QA. Find 3 fatal flaws and fixes. Be harsh.', f"Plan: {ceo}\nResearch: {research}", project, "QA")

print("\n===== APPROVAL TEST =====")
# This is a simulated dangerous action - must ask you
if need_approval("Spend AED 5000 on date ads"):
    print("→ Would execute spend (but this is a test, not real)")
else:
    print("→ Spend blocked and logged. System is safe.")

print("\nDone. All tasks are in ai_company.db - nothing invented.")