FROM ollama/ollama:latest

RUN apt-get update && apt-get install -y python3 python3-pip && rm -rf /var/lib/apt/lists/*
RUN pip3 install runpod requests --break-system-packages

COPY handler.py /handler.py

# Comma-separated list of models to pull on startup
# Example: OLLAMA_MODELS=qwen3.5:9b,qwen3-embedding:0.6b
ENV OLLAMA_MODELS=""

CMD ["/bin/sh", "-c", "ollama serve & sleep 8 && python3 /handler.py"]
