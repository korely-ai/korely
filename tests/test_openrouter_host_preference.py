"""OPENROUTER_PROVIDER and OPENROUTER_REASONING (8 Dec 2026, the writers' measure).

Without a `provider` object OpenRouter sends a call to the host it ranks first,
by price, often a 4-bit one: a writer measured that way is not the writer a
customer would choose. Both settings are off by default; set, they go with
every write call to OpenRouter as written, and to no other host. A gpt-oss
keeps its floor of reasoning whatever OPENROUTER_REASONING says.
"""
import json

import pytest

from korely_agent.config import AgentSettings, get_settings
from korely_agent.core import llm

ROUTE = '{"only":["deepinfra/bf16"],"allow_fallbacks":false,"data_collection":"deny"}'


class _Answer:
    def __init__(self, body):
        self.body = json.dumps(body).encode()

    def read(self):
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


@pytest.fixture
def sent(monkeypatch):
    out = []

    def urlopen(req, timeout=None):
        out.append(json.loads(req.data.decode()))
        return _Answer({"provider": "DeepInfra", "choices": [{"message": {"content": "ok"}}],
                        "usage": {"prompt_tokens": 1, "completion_tokens": 1}})

    monkeypatch.setattr(llm.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(llm, "_bill", lambda *a, **k: None)
    return out


def call(monkeypatch, base, model, **env):
    for name in ("OPENROUTER_PROVIDER", "OPENROUTER_REASONING"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    get_settings.cache_clear()
    try:
        llm.MistralProvider("k", base).complete(messages=[{"role": "user", "content": "x"}],
                                                model=model)
    finally:
        get_settings.cache_clear()


def test_unset_nothing_is_sent(monkeypatch, sent):
    call(monkeypatch, "https://openrouter.ai/api/v1", "z-ai/glm-5.3-flash")
    assert "provider" not in sent[-1] and "reasoning" not in sent[-1]


def test_set_both_go_to_openrouter_as_written(monkeypatch, sent):
    call(monkeypatch, "https://openrouter.ai/api/v1", "z-ai/glm-5.3-flash",
         OPENROUTER_PROVIDER=ROUTE, OPENROUTER_REASONING='{"enabled":false}')
    assert sent[-1]["provider"] == json.loads(ROUTE)
    assert sent[-1]["reasoning"] == {"enabled": False}


def test_a_gpt_oss_keeps_its_floor(monkeypatch, sent):
    call(monkeypatch, "https://openrouter.ai/api/v1", "openai/gpt-oss-120b",
         OPENROUTER_PROVIDER=ROUTE, OPENROUTER_REASONING='{"enabled":false}')
    assert sent[-1]["reasoning"] == {"effort": "low"}
    assert sent[-1]["provider"] == json.loads(ROUTE)


def test_another_host_gets_neither(monkeypatch, sent):
    call(monkeypatch, "https://api.scaleway.ai/v1", "llama-3.3-70b-instruct",
         OPENROUTER_PROVIDER=ROUTE, OPENROUTER_REASONING='{"enabled":false}')
    assert "provider" not in sent[-1] and "reasoning" not in sent[-1]


def test_the_host_that_answered_is_logged_by_name(monkeypatch, sent, caplog):
    caplog.set_level("INFO", logger=llm.logger.name)
    call(monkeypatch, "https://openrouter.ai/api/v1", "openai/gpt-oss-120b",
         OPENROUTER_PROVIDER=ROUTE)
    assert any("OpenRouter host for openai/gpt-oss-120b: DeepInfra" in r.getMessage()
               for r in caplog.records)


@pytest.mark.parametrize("line", ['["deepinfra"]', "{not json", '"deny"'])
def test_a_line_that_is_not_a_json_object_stops_the_start(line):
    with pytest.raises(ValueError):
        AgentSettings(database_url="sqlite://", openrouter_provider=line)


def test_an_empty_line_is_unset():
    assert AgentSettings(database_url="sqlite://", openrouter_reasoning="  ").openrouter_reasoning is None


# 1.0.45: `allow_fallbacks` said as a JSON boolean, sent as given. Left out,
# OpenRouter takes true, and a pinned host that is down or a name that
# matches no host would send the writes to another host.

@pytest.mark.parametrize("route", [
    '{"order":["deepinfra/fp8"],"data_collection":"deny"}',
    '{"order":["deepinfra/fp8"],"allow_fallbacks":"false"}',
    '{"order":["deepinfra/fp8"],"allow_fallbacks":0}',
    '{"order":["deepinfra/fp8"],"allow_fallbacks":null}',
], ids=["left-out", "a-string", "a-number", "null"])
def test_a_provider_object_that_does_not_say_allow_fallbacks_stops_the_start(route):
    with pytest.raises(ValueError, match="OPENROUTER_PROVIDER must say \"allow_fallbacks\""):
        AgentSettings(database_url="sqlite://", openrouter_provider=route)


@pytest.mark.parametrize("value", [False, True], ids=["false", "true"])
def test_allow_fallbacks_is_sent_as_given(monkeypatch, sent, value):
    route = json.dumps({"order": ["deepinfra/fp8"], "quantizations": ["fp8"],
                        "allow_fallbacks": value, "data_collection": "deny"})
    call(monkeypatch, "https://openrouter.ai/api/v1", "deepseek/deepseek-v4.1-flash-1017",
         OPENROUTER_PROVIDER=route)
    assert sent[-1]["provider"] == json.loads(route)
    assert sent[-1]["provider"]["allow_fallbacks"] is value


def test_the_refusal_names_the_setting_that_does_not_read():
    with pytest.raises(ValueError, match="OPENROUTER_REASONING takes a JSON object"):
        AgentSettings(database_url="sqlite://", openrouter_reasoning="{off")


def test_reasoning_off_on_every_call_whatever_a_stage_asks(monkeypatch, sent):
    """The vocabulary asks to think on one question (services/predicates);
    behind this door the setting decides, the same on every call."""
    for name, value in (("OPENROUTER_PROVIDER", ROUTE), ("OPENROUTER_REASONING", '{"enabled":false}')):
        monkeypatch.setenv(name, value)
    get_settings.cache_clear()
    try:
        writer = llm.MistralProvider("k", "https://openrouter.ai/api/v1",
                                     force_model="deepseek/deepseek-v4.1-flash-1017")
        for think in (True, False):
            writer.complete([{"role": "user", "content": "x"}], reasoning=think)
    finally:
        get_settings.cache_clear()
    assert [b["reasoning"] for b in sent] == [{"enabled": False}] * 2
    assert not any("reasoning_effort" in b for b in sent)
