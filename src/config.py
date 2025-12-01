from pydantic import BaseSettings

class Settings(BaseSettings):
    mitre_data_path: str = "data/mitre_attack_full.json"
    logs_path: str = "data/logs_synthetic.txt"
    gnn_hidden_dim: int = 64
    llm_model_name: str = "gpt2"
    class Config:
        env_file = ".env"

settings = Settings()
