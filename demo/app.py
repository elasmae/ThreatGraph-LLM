import os
import gradio as gr
from src.pipeline.threat_reasoner import ThreatReasoner


pipeline = ThreatReasoner()


def load_sample_logs(max_lines: int = 40) -> str:
    """Load the first N lines of synthetic logs as an example."""
    sample_path = "data/logs_synthetic.txt"
    if not os.path.exists(sample_path):
        return "Sample log file not found. Please generate logs first."
    with open(sample_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return "".join(lines[:max_lines])


def run_analysis(logs: str, question: str):
    """Perform full GNN + LLM analysis over the logs."""
    if not logs.strip():
        return (
            "No logs provided. Please paste logs or load an example.",
            "No GNN output available. Logs are required."
        )
    answer, risk_context = pipeline.analyze(
        question or "What is happening in these logs?",
        logs
    )
    return answer, risk_context


def clear_inputs():
    """Reset all UI fields."""
    return "", "What is happening in these logs?", "", ""


with gr.Blocks(title="ThreatGraph-LLM — Cyber Threat Analysis") as demo:

    # Header
    gr.Markdown(
        """
# ThreatGraph-LLM  

This interface demonstrates Hybrid Pipeline for Cyber Threat Intelligence that integrates:

- A **Graph Neural Network (GNN)** to compute risk scores over MITRE ATT&CK techniques.  
- A **Large Language Model (LLM)** to interpret raw logs and produce an analytical summary.  

Provide raw security logs, optionally load sample logs, and click Analyze to generate a full threat assessment.
        """
    )

    with gr.Row():
        # Input panel
        with gr.Column(scale=1):
            gr.Markdown("### Input")

            logs_box = gr.Textbox(
                label="Security Logs",
                lines=18,
                placeholder="Paste raw logs here...",
            )

            question_box = gr.Textbox(
                label="Analyst Question",
                value="What is happening in these logs?",
                lines=2
            )

            with gr.Row():
                analyze_btn = gr.Button("Analyze", variant="primary")
                load_example_btn = gr.Button("Load Example Logs")
                clear_btn = gr.Button("Clear")

            gr.Markdown(
                """
Logs may include events such as SSH authentication failures, PowerShell downloads,
RDP connection attempts, Mimikatz activity, or LSASS dump attempts.
                """
            )

        # Output panel
        with gr.Column(scale=1):
            gr.Markdown("### Output")

            with gr.Tab("LLM Analysis"):
                analysis_box = gr.Textbox(
                    label="LLM Summary and Recommendations",
                    lines=14
                )

            with gr.Tab("GNN Risk Ranking"):
                gnn_box = gr.Textbox(
                    label="Top MITRE Techniques by GNN Risk Score",
                    lines=10
                )

    # Wiring actions
    analyze_btn.click(
        run_analysis,
        inputs=[logs_box, question_box],
        outputs=[analysis_box, gnn_box],
    )

    load_example_btn.click(
        load_sample_logs,
        inputs=[],
        outputs=logs_box,
    )

    clear_btn.click(
        clear_inputs,
        inputs=[],
        outputs=[logs_box, question_box, analysis_box, gnn_box],
    )

if __name__ == "__main__":
    demo.launch()

