"""Claude Agent SDK を使った基本的なエージェント。"""

import claude_agent_sdk as sdk


def create_agent() -> sdk.Agent:
    """基本的なエージェントを作成する。"""
    agent = sdk.Agent(
        name="assistant",
        model="claude-sonnet-4-6-20250514",
        instructions="あなたは親切なAIアシスタントです。ユーザーの質問に日本語で丁寧に答えてください。",
    )
    return agent


async def run_agent(message: str) -> str:
    """エージェントを実行してレスポンスを取得する。"""
    agent = create_agent()
    result = await sdk.run(agent=agent, messages=[{"role": "user", "content": message}])
    return result.output
