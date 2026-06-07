import os
from datetime import datetime

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

def log_action(user_id, action, result):
    """Записывает действие пользователя в файл {user_id}.log"""
    log_file = os.path.join(LOG_DIR, f"{user_id}.log")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Действие: {action}\nРезультат: {result}\n{'-'*50}\n")