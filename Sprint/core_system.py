import sqlite3, datetime, json, os

DB = "ai_company.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project TEXT, agent TEXT, task TEXT,
        status TEXT DEFAULT 'pending',
        result TEXT, created_at TEXT, updated_at TEXT
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project TEXT, agent TEXT, level TEXT, message TEXT, created_at TEXT
    )""")
    conn.commit(); conn.close()
    print("DB ready: ai_company.db")

def log(project, agent, level, message):
    conn = sqlite3.connect(DB)
    now = datetime.datetime.now().isoformat()
    conn.execute("INSERT INTO logs (project, agent, level, message, created_at) VALUES (?,?,?,?,?)",
                 (project, agent, level, message, now))
    conn.commit(); conn.close()
    print(f"[{level}] {agent}: {message}")

def create_task(project, agent, task):
    conn = sqlite3.connect(DB)
    now = datetime.datetime.now().isoformat()
    cur = conn.execute("INSERT INTO tasks (project, agent, task, created_at, updated_at) VALUES (?,?,?,?,?)",
                       (project, agent, task, now, now))
    conn.commit(); task_id = cur.lastrowid; conn.close()
    log(project, "SYSTEM", "INFO", f"Task {task_id} created for {agent}: {task}")
    return task_id

def complete_task(task_id, result):
    conn = sqlite3.connect(DB)
    now = datetime.datetime.now().isoformat()
    conn.execute("UPDATE tasks SET status='done', result=?, updated_at=? WHERE id=?", (result, now, task_id))
    conn.commit(); conn.close()
    log("SYSTEM", "SYSTEM", "INFO", f"Task {task_id} completed")

if __name__ == "__main__":
    init_db()
    tid = create_task("DesertGold-TEST", "CEO", "Make plan to sell 1000kg dates")
    complete_task(tid, "Plan created - AED 250k revenue")
    print("Test passed - check ai_company.db exists")