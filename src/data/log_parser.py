import re

LOG_PATTERN = re.compile(r"(?P<timestamp>\S+)\s+(?P<host>\S+)\s+(?P<process>\S+)\[(?P<pid>\d+)\]:\s+(?P<message>.+)")

def parse_log_line(line: str):
    m = LOG_PATTERN.match(line.strip())
    return m.groupdict() if m else {}

def parse_log_file(path: str):
    events = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            p = parse_log_line(line)
            if p:
                events.append(p)
    return events

def heuristic_map_to_mitre(event):
    msg = event.get("message", "").lower()
    if "mimikatz" in msg or "lsass" in msg:
        return "T1003"
    if "powershell" in msg and "download" in msg:
        return "T1059"
    if "rdp" in msg:
        return "T1021"
    return "UNKNOWN"
