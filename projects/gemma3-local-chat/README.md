---
title: Gemma 3 Local Chat Demo
emoji: 🤖
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
---
# Gemma 3 Local Chat Demo

A portfolio adaptation of an existing Python command-line project using Gemma 3 1B through Ollama's OpenAI-compatible endpoint. The demo adds an interactive Gradio interface while retaining the original prompt, temperature, completion, latency, and token-throughput measurement workflow.

- Model: `gemma3:1b` (Google Gemma distributed through Ollama)
- Backend: local Ollama service, no external inference API key is required
- Interface: Gradio
- Metrics: response time, input and output tokens and approximate output tokens per second

## Run locally
Install Ollama from its official source and run `ollama pull gemma3:1b`. Start Ollama, create a Python environment, install `requirements.txt` and run `python app.py`. `python cli.py "What is machine learning?"` runs the original-style command-line interface.

## Run in a Hugging Face Space
Create a Docker Space and upload the files in this folder. The container starts Ollama, pulls the specified Gemma model at startup, and starts Gradio on port 7860. The model download may take several minutes. A CPU instance might be slow. Check the Google Gemma model terms, Ollama distribution terms and available Space resources before publishing. No API tokens, personal files, training dataset or model weights are included in this bundle.

## Verification
Run `python -m unittest -v test_engine.py` to check input validation and response/metrics handling against a mocked inference client. These tests do not require model weights or network access; they are not a live inference benchmark.

## Limitations
This is an educational demo, not an independently trained Gemma model. Generated responses may be incorrect. Do not send private or sensitive information. The Docker deployment, remote model download and live inference have not been verified in this environment. The source syntax and packaging were checked locally.
