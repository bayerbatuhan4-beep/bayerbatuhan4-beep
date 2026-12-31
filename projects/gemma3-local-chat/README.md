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

## Optional Docker deployment (not the hosted showcase)
The local application binds to loopback by default; the container binds inside its own network namespace. For a local Docker deployment publish with `-p 127.0.0.1:7860:7860`. Do not expose an unauthenticated inference service to the public internet. The container starts Ollama, pulls the specified Gemma model at startup, and starts Gradio on port 7860. The model download may take several minutes. A CPU instance might be slow. Gemma model weights are subject to the [Google Gemma Terms of Use](https://ai.google.dev/gemma/terms) and [prohibited use policy](https://ai.google.dev/gemma/prohibited_use_policy). The application is an independent educational integration, not a Google product. No API tokens, personal files, training dataset or model weights are included in this bundle.

## Verification
Run `python -m unittest -v test_engine.py` to check input validation and response/metrics handling against a mocked inference client. These tests do not require model weights or network access; they are not a live inference benchmark.

## Limitations
This is an educational demo, not an independently trained Gemma model. Generated responses may be incorrect. Do not send private or sensitive information. The Docker deployment, remote model download and live inference have not been verified in this environment. The source syntax and mocked tests passed in [GitHub Actions](https://github.com/bayerbatuhan4-beep/bayerbatuhan4-beep/actions/runs/52857413354). The [public static showcase](https://huggingface.co/spaces/btubayer/gemma3-local-chat) does not perform hosted inference.
