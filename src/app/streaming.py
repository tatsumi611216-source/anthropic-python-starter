"""ストリーミングレスポンスの例。"""

from collections.abc import Generator

import anthropic


def stream_chat(
    message: str, model: str = "claude-sonnet-4-6-20250514"
) -> Generator[str, None, None]:
    """ストリーミングでチャットレスポンスを取得する。"""
    client = anthropic.Anthropic()

    with client.messages.stream(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": message}],
    ) as stream:
        yield from stream.text_stream


def stream_chat_print(message: str) -> None:
    """ストリーミングレスポンスをリアルタイムで表示する。"""
    for chunk in stream_chat(message):
        print(chunk, end="", flush=True)
    print()
