import torch
from src.config import settings
from src.data.mitre_loader import load_mitre_attack
from src.data.log_parser import parse_log_file
from src.data.graph_builder import build_threat_graph
from src.models.gnn_attack_predictor import AttackGNN
from src.llm.llm_client import LocalLLMClient
from src.llm.graph_rag import build_technique_context, make_prompt

class ThreatReasoner:
    def __init__(self):
        self.mitre = load_mitre_attack(settings.mitre_data_path)
        self.llm = LocalLLMClient(settings.llm_model_name)
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def build_graph(self, log_path):
        logs = parse_log_file(log_path)
        data, idmap = build_threat_graph(self.mitre, logs)
        return data, idmap, logs

    def init_gnn(self, data):
        self.model = AttackGNN(
            data["technique"].x.size(-1),
            data["event"].x.size(-1),
            settings.gnn_hidden_dim
        ).to(self.device)

    def predict(self, data):
        if self.model is None:
            self.init_gnn(data)
        data = data.to(self.device)
        with torch.no_grad():
            return self.model(data).cpu()

    def analyze(self, question, logs_text):
        tmp = "tmp_logs.txt"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(logs_text)
        data,idmap,logs = self.build_graph(tmp)
        scores = self.predict(data)
        ctx = build_technique_context(data, scores, idmap)
        snip = "\n".join(l.get("message","") for l in logs[-10:])
        prompt = make_prompt(question, ctx, snip)
        ans = self.llm.generate(prompt, max_tokens=200)
        return ans, ctx
