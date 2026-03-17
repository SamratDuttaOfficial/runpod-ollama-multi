import runpod
import requests
import time
import os
import subprocess

OLLAMA_BASE = "http://127.0.0.1:11434"

def wait_for_ollama(timeout=120):
    print("Waiting for Ollama to start...")
    for _ in range(timeout):
        try:
            if requests.get(f"{OLLAMA_BASE}/api/tags", timeout=2).status_code == 200:
                print("Ollama is ready.")
                return
        except Exception:
            pass
        time.sleep(1)
    raise RuntimeError("Ollama did not start in time.")

def pull_models():
    models_env = os.environ.get("OLLAMA_MODELS", "").strip()
    if not models_env:
        print("No OLLAMA_MODELS set — skipping pre-pull. Models will be pulled on first request.")
        return
    models = [m.strip() for m in models_env.split(",") if m.strip()]
    for model in models:
        print(f"Pulling model: {model}")
        result = subprocess.run(["ollama", "pull", model], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"Successfully pulled: {model}")
        else:
            print(f"Failed to pull {model}: {result.stderr}")

def handler(job):
    inp = job["input"]

    model = inp.get("model")
    if not model:
        return {"error": "Missing required field: model"}

    method = inp.get("method", "chat")  # chat | generate | embed
    payload = inp.get("payload", {})
    payload["model"] = model
    payload["stream"] = False

    try:
        r = requests.post(
            f"{OLLAMA_BASE}/api/{method}",
            json=payload,
            timeout=6000,
        )
        r.raise_for_status()
        return r.json()
    except requests.exceptions.HTTPError as e:
        return {"error": str(e), "details": r.text}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    wait_for_ollama()
    pull_models()
    runpod.serverless.start({"handler": handler})
