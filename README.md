# AI Router

🇯🇵 Japanese documentation: [README_ja.md](README_ja.md)

AI Router is a Python-based AI orchestration platform that automatically selects the most suitable AI assistant for each development task.

Instead of manually choosing between ChatGPT, Codex, Gemini, or Copilot, AI Router analyzes the request, applies configurable workflow rules, and generates context-aware prompts with project-specific knowledge.

> **One request. One workflow. The right AI.**

---

# Why AI Router?

Modern AI assistants have different strengths.

| AI | Best at |
|----|---------|
| ChatGPT | Architecture, design, code review |
| Codex | Code generation & repository editing |
| Gemini | Long documents, PDFs, log analysis |
| Copilot | Code completion inside VS Code |

Developers constantly switch between these tools.

AI Router automates that decision.

---

# Features

- 🤖 Automatic AI selection
- 📄 YAML-based workflow configuration
- 📝 Intelligent prompt generation
- 🧩 Modular provider architecture
- 📚 Obsidian Knowledge Base integration *(planned)*
- 🌐 GitHub integration *(planned)*
- 🧠 MCP support *(planned)*
- 🔔 Notification integration *(planned)*

---

# Architecture

```
                User Request
                     │
                     ▼
              AI Router (CLI)
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
      Router              Workflow Loader
          │                     │
          └──────────┬──────────┘
                     ▼
              Prompt Builder
                     │
                     ▼
          Selected AI Provider
      (ChatGPT / Codex / Gemini)
```

---

# Directory Structure

```
ai-router
├── app
│   ├── main.py
│   ├── router.py
│   ├── workflow.py
│   ├── prompt_builder.py
│   ├── models.py
│   └── providers
├── config
│   └── workflow.yaml
├── tests
├── pyproject.toml
└── README.md
```

---

# Example

Workflow

```yaml
implementation: Codex
design: ChatGPT
review: ChatGPT
logs: Gemini
```

Input

```
Weather APIのJWT認証を実装したい
```

↓

Detected

```
Task: implementation
```

↓

Selected AI

```
Codex
```

↓

Generated Prompt

```
Read:

- Assistant Rules
- User Profile
- Weather API Specification

Then implement JWT authentication.
```

---

# Roadmap

## Phase 1 ✅

- Workflow Loader
- Task Classification
- AI Routing
- Prompt Builder

## Phase 2 🚧

- OpenAI API
- Gemini API
- GitHub Integration
- Project Detection

## Phase 3

- Obsidian Synchronization
- MCP Server
- Notification System
- Web UI

## Phase 4

- Autonomous AI Workflow
- Multi-Agent Collaboration
- Personal AI Development Platform

---

# Motivation

AI Router is not designed to replace developers.

Its goal is to build a **personal AI development platform** where multiple AI assistants collaborate through configurable workflows.

By separating responsibilities such as design, implementation, review, and documentation, developers can focus on solving problems instead of switching tools.

---

# Current Status

- ✅ Workflow Loader
- ✅ Task Classification
- ✅ AI Selection
- ✅ Prompt Generation

Currently under active development.

---

# License

This project is licensed under the **MIT License**.