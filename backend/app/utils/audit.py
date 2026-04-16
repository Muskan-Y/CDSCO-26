from datetime import datetime

def log_event(action: str):
    with open("audit.log", "a") as f:
        f.write(f"{datetime.now()} | {action}\n")