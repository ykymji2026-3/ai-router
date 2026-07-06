"""Command line entry point for AI Router."""

import sys

from app.router import route_request
from app.workflow import load_workflow


def main() -> None:
    if len(sys.argv) < 2:
        print('使い方: uv run python -m app.main "依頼内容"')
        return

    request = " ".join(sys.argv[1:])
    workflow = load_workflow()
    result = route_request(request=request, workflow=workflow)

    print("===========================")
    print("AI Router")
    print("===========================")
    print(f"Task: {result.task.category}")
    print(f"Selected AI: {result.selected_ai}")
    print()
    print("Reason:")
    print(result.reason)
    print()
    print("Suggested Prompt:")
    print(result.suggested_prompt)


if __name__ == "__main__":
    main()