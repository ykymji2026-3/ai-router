"""Data models for AI Router."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    request: str
    category: str
    project: str | None = None


@dataclass(frozen=True)
class RouteResult:
    task: Task
    selected_ai: str
    reason: str
    suggested_prompt: str