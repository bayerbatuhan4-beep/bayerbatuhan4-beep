import os
import gradio as gr
from engine import generate
from settings import MODEL

def respond(prompt, temperature):
    try:
        answer, metrics = generate(prompt, temperature)
        return answer, metrics
    except ValueError as exc:
        return str(exc), {}
    except Exception:
        return "The local model is unavailable. Check the Ollama service and model installation, then try again.", {}

with gr.Blocks(title="Gemma 3 | Local AI Demo") as demo:
    gr.Markdown("# Gemma 3 | Local AI Demo\nEducational inference demo using Ollama. Responses may be inaccurate; do not enter sensitive information.")
    with gr.Row():
        with gr.Column():
            prompt = gr.Textbox(label="Prompt", placeholder="Explain a basic machine learning concept...", lines=4, max_lines=6)
            temp = gr.Slider(0, 1, step=0.1, value=0, label="Temperature")
            submit = gr.Button("Generate", variant="primary")
        with gr.Column():
            answer = gr.Textbox(label="Model response", lines=8, interactive=False)
            metrics = gr.JSON(label="Inference metrics")
    submit.click(respond, inputs=[prompt, temp], outputs=[answer, metrics], concurrency_limit=1)
    gr.Examples([["What is a neural network?", 0.0], ["Explain supervised learning in Turkish.", 0.2]], inputs=[prompt, temp])

if __name__ == "__main__":
    demo.queue(default_concurrency_limit=1, max_size=10).launch(server_name=os.environ.get("GRADIO_SERVER_NAME", "127.0.0.1"), server_port=7860, share=False)
