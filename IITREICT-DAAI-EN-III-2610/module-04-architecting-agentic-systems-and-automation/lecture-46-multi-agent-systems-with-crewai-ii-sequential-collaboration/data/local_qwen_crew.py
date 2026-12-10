"""A CrewAI LLM that runs Qwen2.5-1.5B-Instruct locally.

Used in class so the crew runs without an API key. With a key, use
crewai.LLM(model="anthropic/claude-sonnet-5-5") (or any provider) instead.
"""
from typing import Any

from crewai import BaseLLM
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-1.5B-Instruct"
_cache = {}
CALLS = []


def _load():
    if not _cache:
        _cache["tok"] = AutoTokenizer.from_pretrained(NAME)
        _cache["model"] = AutoModelForCausalLM.from_pretrained(NAME)
    return _cache["tok"], _cache["model"]


class LocalQwenCrew(BaseLLM):
    model: str = "local-qwen2.5-1.5b"
    max_new_tokens: int = 300

    def call(self, messages: Any, tools=None, callbacks=None, available_functions=None,
             from_task=None, from_agent=None, response_model=None) -> str:
        tok, model = _load()
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]
        msgs = [{"role": m["role"], "content": str(m.get("content", ""))} for m in messages]
        enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
        out = model.generate(**enc, max_new_tokens=self.max_new_tokens, do_sample=False)
        text = tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
        who = getattr(from_agent, "role", "?")
        CALLS.append({"agent": who, "messages": msgs, "prompt_chars": sum(len(m["content"]) for m in msgs), "reply": text})
        return text

    def supports_function_calling(self) -> bool:
        return False

    def supports_stop_words(self) -> bool:
        return False

    def get_context_window_size(self) -> int:
        return 32000
