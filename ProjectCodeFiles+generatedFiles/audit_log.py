from datetime import datetime

LOG_FILE = "audit_log.txt"


def write_log(username, action):

    current_time = datetime.now()

    log_entry = (
        f"{current_time} | "
        f"User: {username} | "
        f"Action: {action}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(log_entry)

    print("Log Written Successfully")