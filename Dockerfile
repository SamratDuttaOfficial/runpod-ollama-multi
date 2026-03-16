FROM ollama/ollama:latest

RUN apt-get update && apt-get install -y python3 python3-pip && rm -rf /var/lib/apt/lists/*
RUN pip3 install runpod requests --break-system-packages

COPY handler.py /handler.py

ENV OLLAMA_MODELS=""

# Override the ollama entrypoint
ENTRYPOINT []
CMD ["/bin/sh", "-c", "ollama serve & sleep 8 && python3 /handler.py"]
