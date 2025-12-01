import torch

def build_technique_context(data, scores, idmap, k=5):
    if scores.numel() == 0:
        return "No techniques were scored by the GNN."
    topv, topi = torch.topk(scores, min(k, scores.numel()))
    inv = {v: k for k, v in idmap["technique"].items()}
    lines = []
    for s, i in zip(topv.tolist(), topi.tolist()):
        lines.append(f"- {inv[i]} | risk_score={s:.3f}")
    return "\n".join(lines)


def make_prompt(question: str, graph_ctx: str, logs: str) -> str:
    return f"""You are an experienced cybersecurity analyst assistant.
You have two main sources of information:
1) A graph-based risk analysis over MITRE ATT&CK techniques produced by a Graph Neural Network (GNN).
2) A set of recent security log lines from endpoints and servers.

### GNN Risk Context (MITRE Techniques)
Each line below is a MITRE technique identifier produced by the GNN with an associated risk score
(higher score means higher probability of being involved in the current attack):

{graph_ctx}

### Recent Security Logs (raw events)
The following logs are the most recent events observed:

{logs}

### Your task
Using ONLY the information above:

1. **High-level summary**
   - Provide a short summary (2–3 sentences) of what is most likely happening in this environment.

2. **MITRE mapping**
   - Identify which MITRE ATT&CK tactics and techniques are most likely involved.
   - Explicitly reference the technique IDs from the GNN context when possible (e.g., T1003 – Credential Dumping).

3. **Attack progression / reasoning**
   - Explain, step by step, how the logs and risky techniques could fit into a plausible attack chain
     (e.g., initial access → execution → credential access → lateral movement).
   - If there is uncertainty, clearly mention it instead of inventing details.

4. **Recommendations for a SOC analyst**
   - Suggest concrete next steps: which hosts, users, or processes to investigate, what artifacts to collect,
     and what containment actions might be appropriate.

5. **Answer the analyst’s question**
   - The human analyst asked: “{question}”.
   - Make sure your answer explicitly addresses this question at the end.

### Style constraints
- Be clear, structured, and concise (no more than 3–5 short paragraphs).
- Do NOT invent external data, IPs, or indicators that are not present in the logs or GNN context.
- If information is insufficient to be confident, say so and explain what additional data would be needed.
"""
