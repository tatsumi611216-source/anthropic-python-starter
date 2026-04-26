# CLAUDE.md - Project Guide for Claude Code

## Project Overview
Anthropic Python SDK + Agent SDK を使ったアプリケーション開発プロジェクト。

## Tech Stack
- Python 3.11+
- Anthropic Python SDK (`anthropic`)
- Claude Agent SDK (`claude-agent-sdk`)
- Ruff (linter + formatter)
- Mypy (type checker)
- Pytest (testing)

## Project Structure
```
src/
  app/       # Claude API を使ったアプリケーションコード
  agents/    # Agent SDK を使ったエージェント定義
tests/       # テストコード
```

## Commands
- `uv run ruff check .` — lint
- `uv run ruff format .` — format
- `uv run mypy src` — type check
- `uv run pytest` — test
- `uv run ruff check . && uv run mypy src && uv run pytest` — all checks

## Code Style
- Ruff でフォーマット・リント（pyproject.toml に設定済み）
- Mypy strict モード
- 型アノテーション必須（src 配下）
- テストファイルは `tests/test_*.py` の命名規則

## Environment
- `.env` に `ANTHROPIC_API_KEY` を設定（.env.example 参照）
- 仮想環境は `uv` で管理

## Git / GitHub
- ブランチ戦略: `main` (本番) + feature ブランチ (`feat/xxx`, `fix/xxx`)
- コミットメッセージ: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:` 等)
- PR 作成時は `.github/pull_request_template.md` のテンプレートに従う
- CI (GitHub Actions): lint → type-check → test → security が全て通ること
- Dependabot が毎週依存関係を自動チェック
- `CODEOWNERS` でレビュー必須

## Model Usage
- 最新モデル: `claude-sonnet-4-6-20250514`（コスト効率）、`claude-opus-4-6-20250414`（最高性能）
- デフォルトは `claude-sonnet-4-6-20250514` を使用
