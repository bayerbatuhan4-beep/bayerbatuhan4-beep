import math
import time
from settings import MODEL, OLLAMA_URL

def generate(prompt, temperature=0.0, model=MODEL, client_factory=None):
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Enter a non-empty prompt.")
    if len(prompt) > 2000:
        raise ValueError("Limit the prompt to 2,000 characters.")
    try:
        temperature = float(temperature)
    except (TypeError, ValueError):
        raise ValueError("Temperature must be between zero and one.") from None
    if not math.isfinite(temperature) or not 0 <= temperature <= 1:
        raise ValueError("Temperature must be between zero and one.")
    if client_factory is None:
        from openai import OpenAI
        client_factory = OpenAI
    client = client_factory(base_url=OLLAMA_URL, api_key="ollama", timeout=120.0, max_retries=0)
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt.strip()}],
        temperature=temperature,
        max_tokens=200,
    )
    seconds = time.perf_counter() - start
    usage = response.usage
    in_tokens = getattr(usage, "prompt_tokens", None)
    out_tokens = getattr(usage, "completion_tokens", None)
    rate = out_tokens / seconds if out_tokens is not None and seconds > 0 else None
    answer = response.choices[0].message.content or ""
    return answer.strip(), {
        "model": model,
        "input_tokens": in_tokens,
        "output_tokens": out_tokens,
        "latency_seconds": round(seconds, 2),
        "output_tokens_per_second": round(rate, 1) if rate is not None else None,
    }
