"""ツールを持つエージェントの例。"""

from typing import Any

import claude_agent_sdk as sdk


def search_database(query: str) -> list[dict[str, Any]]:
    """データベース検索のモック。実際の実装に置き換えてください。"""
    return [
        {"id": 1, "title": f"Result for: {query}", "score": 0.95},
    ]


# ツール定義
search_tool = sdk.Tool(
    name="search_database",
    description="データベースからクエリに一致する情報を検索します。",
    input_schema={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "検索クエリ"},
        },
        "required": ["query"],
    },
    handler=search_database,
)


def create_tool_agent() -> sdk.Agent:
    """ツール付きエージェントを作成する。"""
    return sdk.Agent(
        name="researcher",
        model="claude-sonnet-4-6-20250514",
        instructions="あなたはリサーチアシスタントです。ツールを使って情報を検索し、回答してください。",
        tools=[search_tool],
    )
