FROM ollama/ollama:latest
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv && rm -rf /var/lib/apt/lists/*
RUN python3 -m venv /opt/demo-venv
ENV PATH=/opt/demo-venv/bin:$PATH
RUN useradd -m -u 1000 appuser
WORKDIR /home/appuser/app
COPY --chown=appuser:appuser requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY --chown=appuser:appuser . .
ENV HOME=/home/appuser OLLAMA_HOST=127.0.0.1:11434 OLLAMA_MODELS=/home/appuser/.ollama/models OLLAMA_MODEL=gemma3:1b GRADIO_SERVER_NAME=0.0.0.0
USER 1000
EXPOSE 7860
ENTRYPOINT []
CMD ["bash", "start.sh"]
