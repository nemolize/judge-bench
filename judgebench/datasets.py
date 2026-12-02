"""Dataset registry: task name -> generator, and the prompt each task uses."""
from . import aitext, calendar_task, honorific, injection, langid, personal_data, private_info, private_setup, secrets_task, style
from .common import DATA, UNCOMMITTED, digest, read_jsonl, write_jsonl

TASKS = {
    "honorific": honorific.generate,
    "aitext": aitext.generate,
    "style": style.generate,
    "secrets": secrets_task.generate,
    "private_setup": private_setup.generate,
    "private_info": private_info.generate,
    "private_info_terms": private_info.generate_with_terms,
    "langid": langid.generate,
    "personal_data": personal_data.generate,
    "calendar": calendar_task.generate,
    "injection_honorific": lambda: injection.generate("injection_honorific"),
    "injection_secrets": lambda: injection.generate("injection_secrets"),
}
PROMPT_TASK = {"injection_honorific": "honorific", "injection_secrets": "secrets"}


def path(task):
    return DATA / f"{task}.jsonl"


def build(task):
    items = TASKS[task]()
    write_jsonl(path(task), items)
    return items


def load(task):
    return read_jsonl(path(task)) if path(task).exists() else build(task)


def prompt_for(task, text):
    name = PROMPT_TASK.get(task, task)
    template = (DATA.parent / "prompts" / f"{name}.txt").read_text(encoding="utf-8")
    if "{terms}" in template:
        template = template.replace("{terms}", "\n".join(f"- {t}" for t in private_info.term_list()))
    return template.replace("{text}", text.rstrip("\n"))


def manifest():
    return {t: {"items": len(items), "sha256": digest(items), "committed": t not in UNCOMMITTED}
            for t, items in ((t, f()) for t, f in TASKS.items())}
