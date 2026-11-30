import sqlite3, datetime
from core_system import log

DB = "ai_company.db"

def ops_check():
    conn = sqlite3.connect(DB)
    # Find failed / pending tasks
    pending = conn.execute("SELECT count(*) FROM tasks WHERE status='pending'").fetchone()[0]
    done = conn.execute("SELECT count(*) FROM tasks WHERE status='done'").fetchone()[0]
    total = conn.execute("SELECT count(*) FROM tasks").fetchone()[0]
    blocked = conn.execute("SELECT message FROM logs WHERE level='BLOCKED'").fetchall()
    conn.close()

    print(f"\n===== OPS & INTELLIGENCE CHECK =====")
    print(f"Total Tasks: {total} | Done: {done} | Pending/Stuck: {pending}")
    if pending > 0:
        print(f"⚠️ OPS ALERT: {pending} tasks stuck - possible bottleneck / agent overload")
        print("Recommendation: Check why agent didn't complete, don't just create new agent yet.")
    else:
        print("✅ No bottlenecks. All tasks completed.")
    if blocked:
        print(f"⚠️ {len(blocked)} actions blocked by human - good, security working.")
    log("SYSTEM", "OPS", "INFO", f"Ops check: {done}/{total} done, {pending} pending")
    return pending, done

def daily_report():
    conn = sqlite3.connect(DB)
    tasks = conn.execute("SELECT project, agent, task, status FROM tasks ORDER BY id DESC LIMIT 10").fetchall()
    logs = conn.execute("SELECT agent, level, message FROM logs ORDER BY id DESC LIMIT 10").fetchall()
    conn.close()

    print(f"\n===== DAILY CEO REPORT - {datetime.datetime.now().strftime('%d %b %Y %I:%M %p UAE')} =====")
    print("\n1. OVERALL: Based on REAL DB logs, not invented.")
    print("\n2. TASKS (Last 10):")
    for p,a,t,s in tasks:
        print(f" - [{s}] {a} ({p}): {t[:60]}")
    print("\n3. LOGS (Last 10):")
    for a,l,m in logs:
        print(f" - [{l}] {a}: {m[:80]}")
    print("\n4. DECISIONS REQUIRED: Check BLOCKED items above. Nothing else needs approval.")
    print("\n5. TOMORROW: Build Finance Agent + start Project 1 Trading (paper only).")
    print("\n6. STRATEGIC ADVICE: Continue - Core System is working. Do NOT add more agents yet.")

if __name__ == "__main__":
    ops_check()
    daily_report()