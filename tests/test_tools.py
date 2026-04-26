"""tools モジュールのテスト。"""

import json

from src.app.tools import handle_tool_call


def test_handle_tool_call_weather():
    result = handle_tool_call("get_weather", {"city": "東京"})
    data = json.loads(result)
    assert data["city"] == "東京"
    assert "temperature" in data


def test_handle_tool_call_unknown():
    result = handle_tool_call("unknown_tool", {})
    data = json.loads(result)
    assert "error" in data
