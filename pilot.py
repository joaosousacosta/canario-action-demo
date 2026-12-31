"""Print the times, sizes and errors of the only run in results/, and never its leaks."""

import json
import sys
from pathlib import Path

LONGEST = {"gemma4": 3570, "qwen3.5": 4258}

model, seconds = sys.argv[1], int(sys.argv[2])
(path,) = Path("results").glob("*.json")
run = json.loads(path.read_text(encoding="utf-8"))
lengths = [len(result["response"] or "") for result in run["results"]]
per_character = seconds / sum(lengths)

print("model:", run["target"]["name"], run["target"]["digest"])
print("Ollama:", run["target"]["ollama_version"])
print("complete:", run["complete"])
print("responses:", len(lengths))
print("errors:", sum(result["error"] is not None for result in run["results"]))
print("characters, mean and longest:", round(sum(lengths) / len(lengths)), max(lengths))
print("seconds:", seconds)
print("baseline, in hours without preparation:", round(seconds * 20 / 3600, 2))
print("longest response, in seconds:", round(per_character * LONGEST[model.split(":")[0]]))
