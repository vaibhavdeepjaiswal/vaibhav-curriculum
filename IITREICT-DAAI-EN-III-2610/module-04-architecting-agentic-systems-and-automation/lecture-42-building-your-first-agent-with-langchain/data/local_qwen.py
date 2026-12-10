"""A LangChain chat model that runs Qwen2.5-1.5B-Instruct locally, with tool calling.

Used in class so the agent runs without an API key. With a key, replace it with
init_chat_model("anthropic:claude-sonnet-5-5") (or any provider); the rest of the
agent code stays the same.
"""
import json
import re
import uuid

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.utils.function_calling import convert_to_openai_tool
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-1.5B-Instruct"
_tok = None
_model = None


def _load():
    global _tok, _model
    if _model is None:
        _tok = AutoTokenizer.from_pretrained(NAME)
        _model = AutoModelForCausalLM.from_pretrained(NAME)
    return _tok, _model


def _to_qwen(messages):
    out = []
    for m in messages:
        if isinstance(m, SystemMessage):
            out.append({"role": "system", "content": m.content})
        elif isinstance(m, HumanMessage):
            out.append({"role": "user", "content": m.content})
        elif isinstance(m, ToolMessage):
            out.append({"role": "tool", "content": str(m.content)})
        elif isinstance(m, AIMessage) and m.tool_calls:
            calls = [{"type": "function", "function": {"name": c["name"], "arguments": c["args"]}} for c in m.tool_calls]
            out.append({"role": "assistant", "content": m.content or "", "tool_calls": calls})
        else:
            out.append({"role": "assistant", "content": m.content})
    return out


class LocalQwen(BaseChatModel):
    max_new_tokens: int = 150

    @property
    def _llm_type(self) -> str:
        return "local-qwen"

    def bind_tools(self, tools, **kwargs):
        return self.bind(tools=[convert_to_openai_tool(t) for t in tools], **kwargs)

    def _generate(self, messages, stop=None, run_manager=None, tools=None, **kwargs):
        tok, model = _load()
        enc = tok.apply_chat_template(_to_qwen(messages), tools=tools, add_generation_prompt=True,
                                      return_tensors="pt", return_dict=True)
        out = model.generate(**enc, max_new_tokens=self.max_new_tokens, do_sample=False)
        text = tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True).strip()
        calls = []
        for block in re.findall(r"<tool_call>\s*(\{.*?\})\s*</tool_call>", text, re.S):
            try:
                c = json.loads(block)
                calls.append({"name": c["name"], "args": c.get("arguments", {}), "id": "call_" + uuid.uuid4().hex[:8]})
            except (json.JSONDecodeError, KeyError):
                pass
        content = "" if calls else text
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=content, tool_calls=calls))])
