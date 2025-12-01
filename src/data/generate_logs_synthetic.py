import random
from datetime import datetime, timedelta

PROCESSES = [
    ("sshd", []),
    ("powershell", ["download", "invoke-mimikatz", "bypass", "encodedcommand"]),
    ("rdp", ["connection", "clipboard", "drive-mapping"]),
    ("mimikatz", ["lsass", "sekurlsa", "logonpasswords"]),
    ("svchost", ["service", "restart", "config"]),
    ("chrome", ["http request", "https request", "websocket"]),
]

IPS_INTERNAL = ["10.0.0." + str(i) for i in range(1, 50)]
IPS_EXTERNAL = ["203.0.113." + str(i) for i in range(1, 10)]
USERS = ["admin", "root", "john", "service-account", "backup", "sqluser"]

def random_timestamp(start: datetime, i: int):
    return (start + timedelta(seconds=i * random.randint(1, 20))).strftime("%Y-%m-%d %H:%M:%S")

def generate_log_line(ts: str):
    host = f"host{random.randint(1,5)}"
    proc, actions = random.choice(PROCESSES)
    pid = random.randint(100, 9999)
    msg_type = random.random()

    if proc == "sshd" and msg_type < 0.4:
        user = random.choice(USERS)
        return f"{ts} {host} {proc}[{pid}]: Failed password for invalid user {user} from {random.choice(IPS_EXTERNAL)} port {random.randint(1024,65535)} ssh2"
    if proc == "powershell" and msg_type < 0.5:
        ip = random.choice(IPS_EXTERNAL + IPS_INTERNAL)
        return f"{ts} {host} {proc}[{pid}]: powershell download payload from {ip}"
    if proc == "mimikatz" and msg_type < 0.7:
        return f"{ts} {host} {proc}[{pid}]: lsass dump attempt detected"
    if proc == "rdp" and msg_type < 0.6:
        ip = random.choice(IPS_INTERNAL + IPS_EXTERNAL)
        return f"{ts} {host} {proc}[{pid}]: rdp connection attempt from {ip}"
    action = random.choice(actions) if actions else "normal activity"
    return f"{ts} {host} {proc}[{pid}]: {action}"

def generate_logs(n: int = 10000, out_path: str = "data/logs_synthetic.txt"):
    start = datetime(2025, 1, 1, 0, 0, 0)
    with open(out_path, "w", encoding="utf-8") as f:
        for i in range(n):
            ts = random_timestamp(start, i)
            line = generate_log_line(ts)
            f.write(line + "\n")
    print(f"Wrote {n} log lines to {out_path}")

if __name__ == "__main__":
    generate_logs()
