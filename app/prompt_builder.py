"""Prompt generation utilities."""

from app.models import Task


def build_prompt(task: Task, selected_ai: str) -> str:
    """Build a suggested prompt for the selected AI."""
    base_files = [
        "03_AI/Assistant Rules.md",
        "03_AI/User Profile.md",
    ]

    if task.category == "review":
        base_files.append("03_AI/Review Rules.md")

    if task.project:
        base_files.append(f"01_Projects/{task.project}.md")

    files_text = "\n".join(f"- {file}" for file in base_files)

    return f"""以下のファイルを読んでから対応してください。

{files_text}

担当AI: {selected_ai}
タスク種別: {task.category}

依頼内容:
{task.request}
"""