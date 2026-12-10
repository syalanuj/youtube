"""Write every task prompt to prompts/<task_id>.md (the exact text each model sees)."""
import pathlib
from harness import load_tasks, build_prompt
out = pathlib.Path(__file__).parent / "prompts"
out.mkdir(exist_ok=True)
for t in load_tasks():
    (out / f"{t.ID}.md").write_text(build_prompt(t))
print(len(list(out.glob("*.md"))), "prompts written")
