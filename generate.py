import base64
import io
from pathlib import Path

from PIL import Image
import requests


def generate_single_visual(
    tunnel_url: str,
    text: str,
    steps: int = 4,
    size: int = 512,
    out_file: str = "outputs/result.png",
    timeout: int = 300,
) -> Path:
    endpoint = f"{tunnel_url.rstrip('/')}/generate"
    resp = requests.post(
        endpoint,
        json={"text": text.strip(), "steps": int(steps), "size": int(size)},
        timeout=timeout,
    )
    resp.raise_for_status()
    data = resp.json()

    print("\n--- Qwen Planner Output ---")
    print("Concept      :", data.get("concept"))
    print("Metaphor     :", data.get("metaphor"))
    print("Visual Prompt:", data.get("visual_prompt"))
    print("Raw JSON     :", data.get("raw_llm_output"))
    print("---------------------------\n")

    b64_img = data.get("image")
    if not b64_img:
        raise RuntimeError("No 'image' returned by server.")

    dest = Path(out_file)
    dest.parent.mkdir(parents=True, exist_ok=True)

    raw_bytes = base64.b64decode(b64_img)
    with Image.open(io.BytesIO(raw_bytes)) as img:
        img.save(dest, format="PNG")

    return dest


if __name__ == "__main__":
    TUNNEL_URL = "https://jill-silicon-storage-fishing.trycloudflare.com"
    CONCEPT = "water cycle"

    saved_path = generate_single_visual(
        tunnel_url=TUNNEL_URL,
        text=CONCEPT,
        steps=4,
        size=512,
        out_file="outputs/result.png",
    )
    print("Saved image:", saved_path.resolve())