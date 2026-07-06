"""Task routing logic for AI Router."""

from app.models import RouteResult, Task
from app.prompt_builder import build_prompt


TASK_KEYWORDS: dict[str, list[str]] = {
    "implementation": [
        "実装",
        "修正",
        "リファクタ",
        "README",
        "readme",
        "ファイル編集",
        "作成",
        "追加",
        "更新",
        "コード",
    ],
    "design": [
        "設計",
        "仕様",
        "方針",
        "構成",
        "アーキテクチャ",
        "どう作る",
    ],
    "review": [
        "レビュー",
        "確認",
        "セキュリティ",
        "ベストプラクティス",
        "問題ないか",
        "安全",
    ],
    "logs": [
        "ログ",
        "エラー",
        "障害",
        "stacktrace",
        "traceback",
        "大量",
        "PDF",
        "pdf",
    ],
}


def detect_category(request: str) -> str:
    """Detect task category from user request."""
    for category, keywords in TASK_KEYWORDS.items():
        if any(keyword.lower() in request.lower() for keyword in keywords):
            return category

    return "design"


def route_request(request: str, workflow: dict[str, str], project: str | None = None) -> RouteResult:
    """Route user request to the best AI based on workflow rules."""
    category = detect_category(request)
    selected_ai = workflow.get(category, "ChatGPT")

    task = Task(
        request=request,
        category=category,
        project=project,
    )

    suggested_prompt = build_prompt(task=task, selected_ai=selected_ai)

    return RouteResult(
        task=task,
        selected_ai=selected_ai,
        reason=f"入力内容から {category} と判定し、workflow.yaml に従って {selected_ai} を選択しました。",
        suggested_prompt=suggested_prompt,
    )