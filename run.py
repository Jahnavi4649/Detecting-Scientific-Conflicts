import json
import os
from pathlib import Path

from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
model = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")


def call_model(prompt):
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    return json.loads(response.text)


config = json.loads(Path("prompts.json").read_text(encoding="utf-8"))
instructions = config["instructions"].format(
    categories=", ".join(config["categories"])
)

Path("outputs").mkdir(exist_ok=True)
print(f"Using {model}")

for pair_file in sorted(Path("inputs").glob("pair*.json")):
    pair = json.loads(pair_file.read_text(encoding="utf-8"))

    for name, strategy in config["strategies"].items():
        prompt = config["template"].format(
            strategy=strategy,
            instructions=instructions,
            paper_a=pair["paper_a"],
            paper_b=pair["paper_b"],
        )
        answer = call_model(prompt)
        output = Path("outputs") / f"{pair['pair_id']}_{name}.json"
        output.write_text(json.dumps(answer, indent=2) + "\n", encoding="utf-8")
        print(f"Saved {output}")
