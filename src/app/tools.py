"""Tool use (Function calling) の例。"""

import json
from typing import Any

import anthropic

# ツール定義
TOOLS: list[anthropic.types.ToolParam] = [
    {
        "name": "get_weather",
        "description": "指定された都市の現在の天気を取得します。",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "天気を取得する都市名 (例: 東京)",
                },
            },
            "required": ["city"],
        },
    },
]


def handle_tool_call(tool_name: str, tool_input: dict[str, Any]) -> str:
    """ツール呼び出しを処理する。実際のAPIに置き換えてください。"""
    if tool_name == "get_weather":
        city = tool_input["city"]
        return json.dumps({"city": city, "temperature": 22, "condition": "晴れ"})
    return json.dumps({"error": f"Unknown tool: {tool_name}"})


def chat_with_tools(message: str) -> str:
    """ツールを使ったチャット呼び出し (ツールループ付き)。"""
    client = anthropic.Anthropic()
    messages: list[anthropic.types.MessageParam] = [
        {"role": "user", "content": message}
    ]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6-20250514",
            max_tokens=1024,
            tools=TOOLS,
            messages=messages,
        )

        # ツール呼び出しがなければ最終回答を返す
        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return ""

        # ツール呼び出しを処理
        messages.append({"role": "assistant", "content": response.content})

        tool_results: list[anthropic.types.ToolResultBlockParam] = []
        for block in response.content:
            if block.type == "tool_use":
                result = handle_tool_call(block.name, block.input)  # type: ignore[arg-type]
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )

        messages.append({"role": "user", "content": tool_results})
