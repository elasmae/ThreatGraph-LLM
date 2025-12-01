# ThreatGraph-LLM

Log Analysis & Threat Scoring Using GNNs and LLMs

ThreatGraph-LLM is a lightweight system that processes raw security logs, builds an attack graph, computes risk scores using a Graph Neural Network (GNN), and generates a clear threat summary using a Large Language Model (LLM).

---

## Features

* Synthetic data generators for testing and development
* Heterogeneous attack graph construction from log events
* GNN-based scoring of MITRE ATT&CK techniques
* LLM-generated summaries and recommendations
* Gradio web interface for fast testing and demos

---

## Project Structure

```
ThreatGraph-LLM/
│
├── data/
│   ├── mitre_attack_full.json
│   ├── logs_synthetic.txt
│
├── src/
│   ├── data/
│   │   ├── mitre_loader.py
│   │   ├── log_parser.py
│   │   ├── graph_builder.py
│   │   ├── generate_mitre_synthetic.py
│   │   └── generate_logs_synthetic.py
│   │
│   ├── models/
│   │   └── gnn_attack_predictor.py
│   │
│   ├── llm/
│   │   ├── llm_client.py
│   │   └── graph_rag.py
│   │
│   └── pipeline/
│       └── threat_reasoner.py
│
├── demo/
│   └── app.py
│
├── requirements.txt
└── README.md
```


## Running the Demo

To launch the Gradio interface:

```bash
python demo/app.py
```

This opens a local web UI where you can:

* Paste raw logs
* Load example logs
* Ask an analysis question
* View both:

  * LLM output
  * GNN-based risk ranking

---

## Synthetic Data Generators

Generate a larger MITRE-like dataset:

```bash
python -m src.data.generate_mitre_synthetic
```

Generate synthetic logs:

```bash
python -m src.data.generate_logs_synthetic
```

Both scripts can generate thousands of entries for development and testing.

---

## How It Works 

1. Logs are parsed and converted into event nodes
2. Events are mapped to MITRE technique IDs
3. A heterogeneous graph is built
4. A GNN model computes risk scores for each technique
5. An LLM uses the scores + logs to produce a structured summary

---

## Configuration

Settings are defined in:

```
src/config.py
```

Key fields:

* Path to MITRE JSON file
* Path to log file
* GNN hidden size
* Choice of LLM model

## License

MIT License.
Author : Asmae EL MAHJOUBI

---

