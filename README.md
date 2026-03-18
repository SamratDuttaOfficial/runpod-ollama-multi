# runpod-ollama-multi

A RunPod serverless worker that runs Ollama with multiple models, selectable per request.

## Deploy on RunPod

1. Fork or clone this repo
2. Connect your GitHub repo to a RunPod Serverless endpoint via Custom Deployment
3. Set the following environment variables in your endpoint configuration:

| Variable | Description | Example |
|---|---|---|
| OLLAMA_MODELS | Comma-separated list of models to pull on startup | `qwen3.5:9b,qwen3-embedding:0.6b` |

4. Attach a network volume at `/runpod-volume` to cache models across cold starts
5. Set container disk to at least 40 GB
6. Create a GitHub release to trigger the build

## Request Format

### Chat
```json
{
  "input": {
    "model": "qwen3.5:9b",
    "method": "chat",
    "payload": {
      "messages": [
        { "role": "user", "content": "Hello" }
      ]
    }
  }
}
```

### Generate
```json
{
  "input": {
    "model": "qwen3.5:4b",
    "method": "generate",
    "payload": {
      "prompt": "Why is the sky blue?"
    }
  }
}
```

### Embed
```json
{
  "input": {
    "model": "qwen3-embedding:0.6b",
    "method": "embed",
    "payload": {
      "input": "Hello world"
    }
  }
}
```

## Notes

- Any model available on [ollama.com/library](https://ollama.com/library) can be used
- Models not in `OLLAMA_MODELS` will be pulled on first request and cached to the network volume
- Streaming is not supported in serverless mode
