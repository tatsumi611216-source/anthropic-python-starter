"""Anthropic API クライアントのセットアップと基本的な使い方。"""

import anthropic


def create_client() -> anthropic.Anthropic:
    """Anthropicクライアントを作成する。

    ANTHROPIC_API_KEY 環境変数から自動的にキーを読み込む。
    """
    return anthropic.Anthropic()


def create_async_client() -> anthropic.AsyncAnthropic:
    """非同期Anthropicクライアントを作成する。"""
    return anthropic.AsyncAnthropic()


def chat(message: str, model: str = "claude-sonnet-4-6-20250514") -> str:
    """シンプルなチャット呼び出し。"""
    client = create_client()
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": message}],
    )
    return response.content[0].text  # type: ignore[union-attr]


async def chat_async(message: str, model: str = "claude-sonnet-4-6-20250514") -> str:
    """非同期チャット呼び出し。"""
    client = create_async_client()
    response = await client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": message}],
    )
    return response.content[0].text  # type: ignore[union-attr]
