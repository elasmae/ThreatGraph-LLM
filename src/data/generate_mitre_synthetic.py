import json
import random

TACTICS = [
    "Initial Access", "Execution", "Persistence", "Privilege Escalation",
    "Defense Evasion", "Credential Access", "Discovery", "Lateral Movement",
    "Collection", "Command and Control", "Exfiltration", "Impact"
]

BASE_TECHNIQUES = [
    ("T1003", "Credential Dumping", "Credential Access"),
    ("T1059", "Command & Scripting Interpreter", "Execution"),
    ("T1021", "Remote Services", "Lateral Movement"),
    ("T1047", "Windows Management Instrumentation", "Execution"),
    ("T1071", "Application Layer Protocol", "Command and Control"),
    ("T1105", "Ingress Tool Transfer", "Command and Control"),
    ("T1082", "System Information Discovery", "Discovery"),
    ("T1087", "Account Discovery", "Discovery"),
]

def generate_synthetic_mitre(n_extra: int = 80):
    data = []
    for tid,name,tactic in BASE_TECHNIQUES:
        data.append({"id": tid, "name": name, "tactic": tactic, "related": []})
    for i in range(n_extra):
        tid = f"T9{i:03d}"
        tactic = random.choice(TACTICS)
        name = f"Synthetic Technique {i} ({tactic})"
        data.append({"id": tid, "name": name, "tactic": tactic, "related": []})
    ids = [t["id"] for t in data]
    for t in data:
        rel = random.sample(ids, k=min(3, len(ids)))
        t["related"] = [r for r in rel if r != t["id"]]
    return data

if __name__ == "__main__":
    out_path = "data/mitre_attack_full.json"
    mitre = generate_synthetic_mitre(n_extra=120)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(mitre, f, indent=2)
    print(f"Wrote {len(mitre)} techniques to {out_path}")
