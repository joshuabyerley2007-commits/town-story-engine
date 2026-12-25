"""From the engine root, run python examples/billy_jump/prepare.py."""
import json
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
target = root / "bounce" / "clips" / "billy_jump"
plan = (here / "plan.json").read_text(encoding="utf8")
beats = json.loads(plan)["beats"]
for beat in beats:
    for action in beat["do"]:
        assert action["who"] in beat["place"]
        assert 0 <= int(action["at"][1:]) < len(beat["text"].split())
    for shot in beat["shots"]:
        assert shot["on"] in beat["place"]
script = " ".join(beat["text"] for beat in beats)
target.mkdir(parents=True, exist_ok=False)
(target / "plan.json").write_text(plan, encoding="utf8")
subprocess.run([sys.executable, "make_video.py", "new", "billy_jump", "--text", script],
               cwd=root, check=True)
print("Prepared billy_jump. No voice or render requested.")
